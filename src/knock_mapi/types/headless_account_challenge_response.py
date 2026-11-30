# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["HeadlessAccountChallengeResponse"]


class HeadlessAccountChallengeResponse(BaseModel):
    """A proof-of-work challenge.

    Find a nonce for which the SHA-256 hash of `<challenge>:<nonce>` starts with `difficulty` zero bits, then send both when creating the account. A difficulty of 0 means no proof of work is needed right now.
    """

    algorithm: Literal["sha256"]
    """The hash function to use."""

    challenge: str
    """The challenge to hash. It can be used for one account."""

    difficulty: int
    """How many leading zero bits the hash must have."""

    expires_at: datetime
    """When the challenge stops being accepted."""
