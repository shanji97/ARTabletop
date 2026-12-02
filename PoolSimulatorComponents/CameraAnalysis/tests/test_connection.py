import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from connection import UsbTcpSender


class UsbTcpSenderTests(unittest.TestCase):
    @patch("connection.socket.socket")
    def test_failed_connect_closes_socket_and_close_is_idempotent(self, socket_factory):
        sock = socket_factory.return_value
        sock.connect.side_effect = ConnectionRefusedError("device-free regression")
        sender = UsbTcpSender(auto_reconnect=False)
        self.addCleanup(sender.close)

        self.assertFalse(sender.connect())
        sock.close.assert_called_once()
        sender.close()
        sock.close.assert_called_once()

    @patch("connection.socket.socket")
    def test_offline_sender_never_opens_a_socket(self, socket_factory):
        sender = UsbTcpSender(is_offline_run=True)
        self.assertTrue(sender.connect())
        self.assertTrue(sender.send("E test"))
        sender.close()

        socket_factory.assert_not_called()

    @patch("connection.socket.socket")
    def test_send_preserves_existing_frame_terminator(self, socket_factory):
        sender = UsbTcpSender()
        self.addCleanup(sender.close)

        self.assertTrue(sender.send("E test\n\n"))

        sock = socket_factory.return_value
        sock.connect.assert_called_once_with(("127.0.0.1", 5005))
        sock.sendall.assert_called_once_with(b"E test\n\n")

    @patch("connection.socket.socket")
    def test_send_reconnects_after_connection_reset(self, socket_factory):
        failed = socket_factory.return_value
        failed.sendall.side_effect = ConnectionResetError
        recovered = Mock()
        socket_factory.side_effect = [failed, recovered]
        sender = UsbTcpSender()
        self.addCleanup(sender.close)

        self.assertTrue(sender.send("E test"))

        failed.close.assert_called_once()
        recovered.sendall.assert_called_once_with(b"E test\n")
