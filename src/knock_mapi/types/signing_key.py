# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["SigningKey"]


class SigningKey(BaseModel):
    """
    A signing key for an environment, used to sign user tokens when enhanced security mode is enabled.
    """

    id: str
    """The unique identifier of the signing key."""

    created_at: datetime
    """The timestamp of when the signing key was created."""

    private_key: Optional[str] = None
    """The RSA private key used to sign user tokens, PEM-encoded in PKCS#8 format.

    Only returned when Knock generates the key, in the response that creates it.
    Knock does not store it, so it can't be retrieved later.
    """
