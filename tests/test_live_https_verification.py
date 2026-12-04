import json
import shutil
import socket
import ssl
import time
import subprocess
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from runtime.app import (
    BoundedThreadingHTTPServer,
    Handler,
    MAX_CONCURRENT_REQUESTS,
    build_tls_context,
)


TOKEN = "integration-test-token-" + ("z" * 40)


class LiveHttpsVerificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        openssl = shutil.which("openssl")
        if not openssl:
            raise unittest.SkipTest("openssl is required for the live TLS integration test")

        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.cert_file = str(Path(cls.temp_dir.name) / "runtime.crt")
        cls.key_file = str(Path(cls.temp_dir.name) / "runtime.key")
        subprocess.run(
            [
                openssl, "req", "-x509", "-newkey", "rsa:2048", "-nodes",
                "-keyout", cls.key_file,
                "-out", cls.cert_file,
                "-days", "1",
                "-subj", "/CN=127.0.0.1",
                "-addext", "subjectAltName=IP:127.0.0.1",
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        cls.previous_token = Handler.api_token
        Handler.api_token = TOKEN
        context = build_tls_context(cls.cert_file, cls.key_file)
        cls.server = BoundedThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.server.socket = context.wrap_socket(
            cls.server.socket,
            server_side=True,
            do_handshake_on_connect=False,
        )
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "server"):
            cls.server.shutdown()
            cls.server.server_close()
            cls.thread.join(timeout=5)
        if hasattr(cls, "previous_token"):
            Handler.api_token = cls.previous_token
        if hasattr(cls, "temp_dir"):
            cls.temp_dir.cleanup()

    def _client_context(self, trust_test_certificate=True):
        # Make the minimum protocol explicit instead of relying on the
        # platform-dependent default protocol floor.
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        context.verify_mode = ssl.CERT_REQUIRED
        context.check_hostname = True
        if trust_test_certificate:
            context.load_verify_locations(cafile=self.cert_file)
        else:
            context.load_default_certs()
        return context

    def test_trusted_client_verifies_certificate_and_hostname(self):
        context = self._client_context(trust_test_certificate=True)
        request = urllib.request.Request(
            f"https://127.0.0.1:{self.port}/v1/executions/not-found",
            headers={"Authorization": f"Bearer {TOKEN}"},
        )
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, context=context, timeout=5)
        # 404 proves the TLS handshake, certificate-chain/IP-SAN verification,
        # and bearer authentication all succeeded before the read-only lookup.
        self.assertEqual(caught.exception.code, 404)
        self.assertEqual(
            json.loads(caught.exception.read().decode())["error"],
            "EXECUTION_RECORD_NOT_FOUND",
        )

    def test_untrusted_certificate_is_rejected_by_client(self):
        context = self._client_context(trust_test_certificate=False)
        request = urllib.request.Request(
            f"https://127.0.0.1:{self.port}/v1/executions/not-found",
            headers={"Authorization": f"Bearer {TOKEN}"},
        )
        with self.assertRaises(urllib.error.URLError) as caught:
            urllib.request.urlopen(request, context=context, timeout=5)
        self.assertIsInstance(caught.exception.reason, ssl.SSLCertVerificationError)

    def test_tls_connection_without_bearer_token_is_unauthorized(self):
        context = self._client_context(trust_test_certificate=True)
        request = urllib.request.Request(
            f"https://127.0.0.1:{self.port}/v1/executions/not-found"
        )
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, context=context, timeout=5)
        self.assertEqual(caught.exception.code, 401)
        self.assertEqual(
            json.loads(caught.exception.read().decode())["error"],
            "AUTHENTICATION_REQUIRED",
        )

    def test_tls_connection_with_invalid_bearer_token_is_unauthorized(self):
        context = self._client_context(trust_test_certificate=True)
        request = urllib.request.Request(
            f"https://127.0.0.1:{self.port}/v1/executions/not-found",
            headers={"Authorization": "Bearer invalid-token"},
        )
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, context=context, timeout=5)
        self.assertEqual(caught.exception.code, 401)
        self.assertEqual(
            json.loads(caught.exception.read().decode())["error"],
            "AUTHENTICATION_REQUIRED",
        )


    def _wait_for_worker_slots(self, expected, timeout=5):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self.server._request_slots._value == expected:
                return
            time.sleep(0.01)
        self.fail(
            f"worker slots did not reach {expected}; "
            f"remaining={self.server._request_slots._value}"
        )

    def _healthy_read_only_request(self, timeout=3):
        context = self._client_context(trust_test_certificate=True)
        request = urllib.request.Request(
            f"https://127.0.0.1:{self.port}/v1/executions/not-found",
            headers={"Authorization": f"Bearer {TOKEN}"},
        )
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, context=context, timeout=timeout)
        self.assertEqual(caught.exception.code, 404)
        return caught.exception.read()

    def test_trusted_certificate_with_wrong_hostname_is_rejected(self):
        raw = socket.create_connection(("127.0.0.1", self.port), timeout=3)
        context = self._client_context(trust_test_certificate=True)
        try:
            with self.assertRaises(ssl.SSLCertVerificationError):
                context.wrap_socket(raw, server_hostname="localhost")
        finally:
            raw.close()

    def test_duplicate_authorization_headers_are_rejected_over_live_tls(self):
        raw = socket.create_connection(("127.0.0.1", self.port), timeout=3)
        context = self._client_context(trust_test_certificate=True)
        tls = context.wrap_socket(raw, server_hostname="127.0.0.1")
        try:
            request = (
                "GET /v1/executions/not-found HTTP/1.1\r\n"
                "Host: 127.0.0.1\r\n"
                f"Authorization: Bearer {TOKEN}\r\n"
                f"Authorization: Bearer {TOKEN}\r\n"
                "Connection: close\r\n\r\n"
            )
            tls.sendall(request.encode())
            response = tls.recv(4096)
            self.assertIn(b"401", response.split(b"\r\n", 1)[0])
        finally:
            tls.close()

    def test_plaintext_http_is_not_served_by_the_tls_listener(self):
        raw = socket.create_connection(("127.0.0.1", self.port), timeout=3)
        raw.settimeout(3)
        try:
            raw.sendall(b"GET /v1/executions/not-found HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n")
            response = raw.recv(4096)
            self.assertEqual(response, b"")
        except (ConnectionResetError, OSError):
            pass
        finally:
            raw.close()

    def test_live_post_remains_blocked(self):
        context = self._client_context(trust_test_certificate=True)
        request = urllib.request.Request(
            f"https://127.0.0.1:{self.port}/v1/execute",
            data=b'{"untrusted":"payload"}',
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(request, context=context, timeout=3)
        self.assertEqual(caught.exception.code, 503)
        self.assertEqual(
            json.loads(caught.exception.read().decode())["status"],
            "BLOCKED",
        )

    def test_healthy_client_remains_responsive_with_stalled_tls_clients(self):
        stalled = [
            socket.create_connection(("127.0.0.1", self.port), timeout=3)
            for _ in range(3)
        ]
        try:
            self._wait_for_worker_slots(MAX_CONCURRENT_REQUESTS - len(stalled))
            started = time.monotonic()
            body = self._healthy_read_only_request(timeout=3)
            self.assertLess(time.monotonic() - started, 3)
            self.assertEqual(
                json.loads(body.decode())["error"],
                "EXECUTION_RECORD_NOT_FOUND",
            )
        finally:
            for connection in stalled:
                connection.close()
        self._wait_for_worker_slots(MAX_CONCURRENT_REQUESTS)

    def test_worker_limit_rejects_excess_tls_connections_and_recovers(self):
        stalled = [
            socket.create_connection(("127.0.0.1", self.port), timeout=3)
            for _ in range(MAX_CONCURRENT_REQUESTS)
        ]
        excess = None
        try:
            self._wait_for_worker_slots(0)
            excess = socket.create_connection(("127.0.0.1", self.port), timeout=3)
            # The server must actively close an excess accepted connection.
            # A timeout is not sufficient evidence of rejection.
            excess.settimeout(1)
            try:
                response = excess.recv(1)
            except (ConnectionResetError, ConnectionAbortedError):
                response = b""
            self.assertEqual(response, b"", "excess connection was not promptly closed")
            self.assertEqual(self.server._request_slots._value, 0)
        finally:
            if excess is not None:
                excess.close()
            for connection in stalled:
                connection.close()
        self._wait_for_worker_slots(MAX_CONCURRENT_REQUESTS)
        self._healthy_read_only_request(timeout=3)

    def test_absolute_deadline_closes_a_trickling_http_header(self):
        from runtime import app as runtime_app
        old_timeout = runtime_app.REQUEST_TIMEOUT_SECONDS
        old_deadline = runtime_app.REQUEST_DEADLINE_SECONDS
        runtime_app.REQUEST_TIMEOUT_SECONDS = 1.5
        runtime_app.REQUEST_DEADLINE_SECONDS = 4
        try:
            raw = socket.create_connection(("127.0.0.1", self.port), timeout=3)
            context = self._client_context(trust_test_certificate=True)
            tls = context.wrap_socket(raw, server_hostname="127.0.0.1")
            tls.settimeout(2)
            tls.sendall(
                b"GET /v1/executions/not-found HTTP/1.1\r\n"
                b"Host: 127.0.0.1\r\n"
                b"X-Trickle: "
            )
            started = time.monotonic()
            sent = 0
            closed = False
            try:
                for _ in range(12):
                    time.sleep(0.5)
                    try:
                        tls.sendall(b"x")
                        sent += 1
                    except (ssl.SSLError, OSError):
                        break
                while True:
                    try:
                        data = tls.recv(4096)
                    except (ssl.SSLError, OSError, TimeoutError):
                        closed = True
                        break
                    if not data:
                        closed = True
                        break
            finally:
                tls.close()
            elapsed = time.monotonic() - started
            self.assertGreaterEqual(sent, 3, "client did not trickle enough data")
            self.assertTrue(closed, "absolute deadline did not close the slow request")
            self.assertLess(elapsed, 7)
            self._wait_for_worker_slots(MAX_CONCURRENT_REQUESTS)
        finally:
            runtime_app.REQUEST_TIMEOUT_SECONDS = old_timeout
            runtime_app.REQUEST_DEADLINE_SECONDS = old_deadline


if __name__ == "__main__":
    unittest.main()
