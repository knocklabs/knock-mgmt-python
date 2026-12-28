# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["SigningKeyCreateParams"]


class SigningKeyCreateParams(TypedDict, total=False):
    environment: Required[str]
    """The slug of the environment to create the signing key in."""

    public_key: str
    """
    The public key of a key pair you generated, PEM-encoded with a
    `BEGIN PUBLIC KEY` header. It must be an RSA key of 2048 to 4096 bits with the
    public exponent 65537, and it can't already be in use by an environment in your
    account. Use a separate key pair for each environment, and never reuse one you
    have replaced, because user tokens signed with it may still be accepted in its
    previous environment. When omitted, Knock generates the key pair.
    """
