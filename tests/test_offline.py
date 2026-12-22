"""The suite must not reach the network; loopback stays open for asyncio on Windows."""

import asyncio
import socket

import pytest
from pytest_socket import SocketConnectBlockedError

OUTSIDE = ("192.0.2.1", 80)  # reserved test address (RFC 5737)


def test_connect_is_blocked() -> None:
    with socket.socket() as sock, pytest.raises(SocketConnectBlockedError):
        sock.settimeout(2)
        sock.connect(OUTSIDE)


def test_connect_ex_is_blocked() -> None:
    with socket.socket() as sock, pytest.raises(SocketConnectBlockedError):
        sock.settimeout(2)
        sock.connect_ex(OUTSIDE)


def test_udp_sendto_is_blocked() -> None:
    with (
        socket.socket(type=socket.SOCK_DGRAM) as sock,
        pytest.raises(SocketConnectBlockedError),
    ):
        sock.sendto(b"x", OUTSIDE)


def test_async_connect_is_blocked() -> None:
    async def connect() -> None:
        await asyncio.wait_for(asyncio.open_connection(*OUTSIDE), timeout=2)

    with pytest.raises(SocketConnectBlockedError):
        asyncio.run(connect())


def test_async_udp_sendto_is_blocked() -> None:
    async def send() -> None:
        loop = asyncio.get_running_loop()
        with socket.socket(type=socket.SOCK_DGRAM) as sock:
            sock.setblocking(False)
            await loop.sock_sendto(sock, b"x", OUTSIDE)

    with pytest.raises(SocketConnectBlockedError):
        asyncio.run(send())


def test_async_loopback_works() -> None:
    async def round_trip() -> bytes:
        async def greet(_: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
            writer.write(b"ok")
            writer.close()
            await writer.wait_closed()

        server = await asyncio.start_server(greet, "127.0.0.1", 0)
        async with server:
            port = server.sockets[0].getsockname()[1]
            reader, writer = await asyncio.open_connection("127.0.0.1", port)
            data = await reader.read()
            writer.close()
            await writer.wait_closed()
            return data

    assert asyncio.run(round_trip()) == b"ok"
