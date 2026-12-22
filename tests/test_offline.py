"""The suite must not reach the network; loopback stays open for asyncio on Windows."""

import asyncio
import socket

import pytest
from pytest_socket import SocketConnectBlockedError


def test_outside_connection_is_blocked() -> None:
    with socket.socket() as sock, pytest.raises(SocketConnectBlockedError):
        sock.settimeout(2)
        sock.connect(("192.0.2.1", 80))  # reserved test address (RFC 5737)


def test_asyncio_event_loop_works() -> None:
    asyncio.run(asyncio.sleep(0))
