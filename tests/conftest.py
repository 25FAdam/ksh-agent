"""Closes the gaps pytest-socket leaves: it only guards ``socket.socket.connect``."""

import asyncio
import socket
import sys
from typing import Any

import pytest
from pytest_socket import SocketConnectBlockedError

LOOPBACK = ["127.0.0.1", "::1"]


def _guard(monkeypatch: pytest.MonkeyPatch, owner: Any, name: str) -> None:
    """Make ``owner.name`` raise when its last argument is a non-loopback address."""
    original = getattr(owner, name)

    def guarded(*args: Any) -> Any:
        address = args[-1]
        if isinstance(address, tuple) and address[0] not in LOOPBACK:
            raise SocketConnectBlockedError(LOOPBACK, address[0])
        return original(*args)

    monkeypatch.setattr(owner, name, guarded)


@pytest.fixture(autouse=True)
def _block_network(monkeypatch: pytest.MonkeyPatch) -> None:
    _guard(monkeypatch, socket.socket, "connect_ex")
    _guard(monkeypatch, socket.socket, "sendto")
    if sys.platform == "win32":
        # The default Windows event loop connects without using socket.connect.
        _guard(monkeypatch, asyncio.IocpProactor, "connect")
        _guard(monkeypatch, asyncio.IocpProactor, "sendto")
