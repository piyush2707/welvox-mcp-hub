import ipaddress
import socket
from urllib.parse import urlparse

import httpx

MAX_BYTES = 500_000
TIMEOUT = 15


def _check_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only http and https URLs are allowed")
    if not parsed.hostname:
        raise ValueError("Invalid URL")
    for info in socket.getaddrinfo(parsed.hostname, None):
        ip = ipaddress.ip_address(info[4][0])
        if (ip.is_private or ip.is_loopback or ip.is_link_local
                or ip.is_reserved or ip.is_multicast):
            raise ValueError("That address is not allowed")


def fetch_docs(url: str) -> str:
    """Download a docs page or OpenAPI JSON, with size and time limits."""
    _check_url(url)
    chunks, total = [], 0
    with httpx.Client(timeout=TIMEOUT, follow_redirects=False) as client:
        with client.stream("GET", url) as r:
            r.raise_for_status()
            for chunk in r.iter_bytes():
                total += len(chunk)
                if total > MAX_BYTES:
                    raise ValueError("Page is too large (500 KB limit)")
                chunks.append(chunk)
    return b"".join(chunks).decode("utf-8", errors="replace")
