import unittest
from unittest.mock import patch

from runtime import app as runtime_app
from runtime.app import (
    BoundedThreadingHTTPServer,
    Handler,
    MAX_CONCURRENT_REQUESTS,
    REQUEST_TIMEOUT_SECONDS,
    REQUEST_DEADLINE_SECONDS,
    validate_execution_payload,
)


VALID_BODY = {
    "execution_id": "request-guard-test",
    "project_id": "project-1",
    "input_version_id": "version-1",
    "plan_id": "plan-1",
    "elements": [],
    "request": {
        "change_type": "FURNITURE",
        "target_ids": ["F01"],
        "instruction": "Move sofa",
    },
}


class TrackingReader:
    def __init__(self):
        self.read_called = False

    def read(self, length):
        self.read_called = True
        return b"{}"


class HttpRequestGuardrailTests(unittest.TestCase):
    def test_valid_payload_passes_schema_validation(self):
        self.assertIsNone(validate_execution_payload(VALID_BODY))

    def test_non_object_payload_is_rejected(self):
        self.assertEqual(validate_execution_payload([]), "REQUEST_SCHEMA_INVALID")

    def test_duplicate_element_ids_are_rejected(self):
        payload = dict(VALID_BODY)
        payload["elements"] = [
            {"element_id": "F01", "element_type": "FURNITURE", "state": "EDITABLE"},
            {"element_id": "F01", "element_type": "FURNITURE", "state": "EDITABLE"},
        ]
        self.assertEqual(validate_execution_payload(payload), "REQUEST_SCHEMA_INVALID")

    def test_unknown_element_state_is_rejected(self):
        payload = dict(VALID_BODY)
        payload["elements"] = [
            {"element_id": "W1", "element_type": "WALL", "state": "UNKNOWN"}
        ]
        payload["request"] = {
            "change_type": "FURNITURE",
            "target_ids": ["W1"],
            "instruction": "Move",
        }
        self.assertEqual(validate_execution_payload(payload), "REQUEST_SCHEMA_INVALID")

    def test_duplicate_target_ids_are_rejected(self):
        payload = dict(VALID_BODY)
        payload["request"] = {
            "change_type": "FURNITURE",
            "target_ids": ["F01", "F01"],
            "instruction": "Move",
        }
        self.assertEqual(validate_execution_payload(payload), "REQUEST_SCHEMA_INVALID")

    def test_missing_required_fields_are_rejected(self):
        self.assertEqual(validate_execution_payload({}), "REQUEST_SCHEMA_INVALID")

    def test_blocked_http_endpoint_returns_before_reading_request_body(self):
        handler = Handler.__new__(Handler)
        handler.path = "/v1/execute"
        handler.rfile = TrackingReader()
        handler._json = lambda status, body: (status, body)
        handler.send_error = lambda status, *args, **kwargs: (status, {"error": "HTTP_ERROR"})
        status, body = handler.do_POST()
        self.assertEqual(status, 503)
        self.assertEqual(body["status"], "BLOCKED")
        self.assertEqual(body["error"], "CANONICAL_EXECUTION_NOT_CONFIGURED")
        self.assertFalse(handler.rfile.read_called)

    def test_worker_thread_start_failure_closes_socket_and_releases_slot(self):
        class Slots:
            def __init__(self):
                self.released = 0

            def acquire(self, blocking=False):
                return True

            def release(self):
                self.released += 1

        server = BoundedThreadingHTTPServer.__new__(BoundedThreadingHTTPServer)
        server._request_slots = Slots()
        closed = []
        server.shutdown_request = lambda request: closed.append(request)
        request = object()

        with patch.object(
            runtime_app.ThreadingHTTPServer,
            "process_request",
            side_effect=RuntimeError("thread start failed"),
        ):
            with self.assertRaisesRegex(RuntimeError, "thread start failed"):
                server.process_request(request, ("127.0.0.1", 12345))

        self.assertEqual(closed, [request])
        self.assertEqual(server._request_slots.released, 1)

    def test_deadline_timer_start_failure_closes_socket_and_releases_slot(self):
        class Slots:
            def __init__(self):
                self.released = 0

            def release(self):
                self.released += 1

        class FailingTimer:
            def __init__(self, *args, **kwargs):
                self.daemon = False

            def start(self):
                raise RuntimeError("timer start failed")

            def cancel(self):
                raise AssertionError("unstarted timer must not be cancelled")

        server = BoundedThreadingHTTPServer.__new__(BoundedThreadingHTTPServer)
        server._request_slots = Slots()
        closed = []
        server.shutdown_request = lambda request: closed.append(request)
        request = object()

        with patch.object(runtime_app, "Timer", FailingTimer):
            with self.assertRaisesRegex(RuntimeError, "timer start failed"):
                server.process_request_thread(request, ("127.0.0.1", 12345))

        self.assertEqual(closed, [request])
        self.assertEqual(server._request_slots.released, 1)

    def test_https_server_has_bounded_concurrency_and_timeouts(self):
        self.assertTrue(issubclass(BoundedThreadingHTTPServer, runtime_app.ThreadingHTTPServer))
        self.assertTrue(BoundedThreadingHTTPServer.daemon_threads)
        self.assertEqual(BoundedThreadingHTTPServer.request_queue_size, 16)
        self.assertEqual(MAX_CONCURRENT_REQUESTS, 8)
        self.assertEqual(REQUEST_TIMEOUT_SECONDS, 5)
        self.assertEqual(REQUEST_DEADLINE_SECONDS, 15)

    def test_accepted_connection_receives_timeout_before_tls_handshake(self):
        class FakeSocket:
            def __init__(self):
                self.timeout = None

            def settimeout(self, value):
                self.timeout = value

        accepted = FakeSocket()
        server = BoundedThreadingHTTPServer.__new__(BoundedThreadingHTTPServer)
        with patch.object(
            runtime_app.ThreadingHTTPServer,
            "get_request",
            return_value=(accepted, ("127.0.0.1", 12345)),
        ):
            request, address = server.get_request()
        self.assertIs(request, accepted)
        self.assertEqual(address, ("127.0.0.1", 12345))
        self.assertEqual(accepted.timeout, REQUEST_TIMEOUT_SECONDS)

    def test_tls_handshake_runs_inside_bounded_worker_with_absolute_deadline(self):
        class FakeSocket:
            def __init__(self):
                self.handshake_called = False

            def do_handshake(self):
                self.handshake_called = True

        request = FakeSocket()
        server = BoundedThreadingHTTPServer.__new__(BoundedThreadingHTTPServer)
        server._request_slots = type("Slots", (), {"release": lambda self: None})()
        with patch.object(runtime_app, "Timer") as timer_class:
            with patch.object(
                runtime_app.ThreadingHTTPServer,
                "process_request_thread",
                return_value=None,
            ):
                server.process_request_thread(request, ("127.0.0.1", 12345))

        self.assertTrue(request.handshake_called)
        timer_class.assert_called_once_with(
            REQUEST_DEADLINE_SECONDS,
            runtime_app._shutdown_expired_request,
            args=(request,),
        )
        timer_class.return_value.start.assert_called_once_with()
        timer_class.return_value.cancel.assert_called_once_with()

    def test_expired_request_deadline_shuts_down_connection(self):
        class FakeSocket:
            def __init__(self):
                self.shutdown_how = None

            def shutdown(self, how):
                self.shutdown_how = how

        request = FakeSocket()
        runtime_app._shutdown_expired_request(request)
        self.assertEqual(request.shutdown_how, runtime_app.socket.SHUT_RDWR)

    def test_runtime_requires_tls_and_binds_https_to_loopback(self):
        env = {
            "ARCH_AGENT_TLS_CERT_FILE": "/secure/runtime.crt",
            "ARCH_AGENT_TLS_KEY_FILE": "/secure/runtime.key",
            "ARCH_AGENT_API_TOKEN": "x" * 48,
        }
        with patch.dict("os.environ", env, clear=True):
            with patch.object(runtime_app, "BoundedThreadingHTTPServer") as server_class:
                with patch.object(runtime_app.ssl, "SSLContext") as context_class:
                    context = context_class.return_value
                    original_socket = server_class.return_value.socket
                    context.wrap_socket.return_value = object()
                    runtime_app.main()

        server_class.assert_called_once_with(("127.0.0.1", 8443), runtime_app.Handler)
        context_class.assert_called_once_with(runtime_app.ssl.PROTOCOL_TLS_SERVER)
        self.assertEqual(context.minimum_version, runtime_app.ssl.TLSVersion.TLSv1_2)
        context.load_cert_chain.assert_called_once_with(
            certfile="/secure/runtime.crt", keyfile="/secure/runtime.key"
        )
        context.wrap_socket.assert_called_once_with(
            original_socket,
            server_side=True,
            do_handshake_on_connect=False,
        )
        server_class.return_value.serve_forever.assert_called_once_with()
        server_class.return_value.server_close.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
