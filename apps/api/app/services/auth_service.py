"""Password hashing and stdlib HS256 JWT utilities for ClearLoop."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
from datetime import UTC, datetime, timedelta
from typing import Any

from app.config import settings

_PBKDF2_PREFIX = "pbkdf2_sha256"
_PBKDF2_ITERATIONS = 120_000


def hash_password(password: str) -> str:
    """Hash a plaintext password using PBKDF2-HMAC-SHA256 with a random salt."""
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        _PBKDF2_ITERATIONS,
    ).hex()
    return f"{_PBKDF2_PREFIX}${_PBKDF2_ITERATIONS}${salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored PBKDF2-SHA256 hash."""
    if not stored_hash or not stored_hash.startswith(f"{_PBKDF2_PREFIX}$"):
        return False
    parts = stored_hash.split("$")
    if len(parts) != 4:
        return False
    _, iter_str, salt, expected_hex = parts
    try:
        iterations = int(iter_str)
    except ValueError:
        return False
    computed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        iterations,
    ).hex()
    return hmac.compare_digest(computed, expected_hex)


def _b64url_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64url_decode(segment: str) -> bytes:
    padding = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + padding)


def create_access_token(
    *,
    subject: str,
    username: str,
    role: str,
    expires_minutes: int | None = None,
) -> tuple[str, int]:
    """Create an HS256-signed JWT access token and return (token, expires_in_seconds)."""
    ttl_minutes = expires_minutes or settings.auth_token_expire_minutes
    expires_in = ttl_minutes * 60
    now = datetime.now(UTC)
    exp = now + timedelta(seconds=expires_in)

    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "sub": subject,
        "username": username,
        "role": role,
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
    }

    header_b64 = _b64url_encode(
        json.dumps(header, separators=(",", ":"), sort_keys=True).encode("utf-8")
    )
    payload_b64 = _b64url_encode(
        json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    )
    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    sig = hmac.new(
        settings.auth_secret_key.encode("utf-8"),
        signing_input,
        hashlib.sha256,
    ).digest()
    token = f"{header_b64}.{payload_b64}.{_b64url_encode(sig)}"
    return token, expires_in


def decode_access_token(token: str) -> dict[str, Any]:
    """Validate HS256 signature and expiration, returning the decoded JWT claims."""
    segments = token.split(".")
    if len(segments) != 3:
        raise ValueError("Malformed JWT structure")

    header_b64, payload_b64, sig_b64 = segments
    try:
        header = json.loads(_b64url_decode(header_b64).decode("utf-8"))
        payload = json.loads(_b64url_decode(payload_b64).decode("utf-8"))
        provided_sig = _b64url_decode(sig_b64)
    except Exception as exc:
        raise ValueError("Invalid JWT encoding") from exc

    if header.get("alg") != "HS256":
        raise ValueError("Unsupported JWT algorithm")

    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    expected_sig = hmac.new(
        settings.auth_secret_key.encode("utf-8"),
        signing_input,
        hashlib.sha256,
    ).digest()
    if not hmac.compare_digest(provided_sig, expected_sig):
        raise ValueError("Invalid JWT signature")

    exp = payload.get("exp")
    if not isinstance(exp, (int, float)) or datetime.now(UTC).timestamp() >= float(exp):
        raise ValueError("JWT token expired")

    if not payload.get("sub"):
        raise ValueError("JWT missing subject")

    return payload
