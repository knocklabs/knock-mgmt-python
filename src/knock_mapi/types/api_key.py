# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["APIKey"]


class APIKey(BaseModel):
    """An API key that authenticates requests to the Knock API in an environment."""

    id: str
    """The unique identifier for the API key."""

    created_at: datetime
    """The timestamp of when the API key was created."""

    name: Optional[str] = None
    """The name of the API key. `null` when the key was created without one."""

    obfuscated_key: str
    """
    The API key with everything but its prefix and last 4 characters hidden, to help
    you recognize it.
    """

    scope: Literal["environment", "user"]
    """What the API key can access.

    An `environment` key can be used without a user token. A `user` key needs a user
    token signed with the environment's signing key, and can only act for that user.
    Secret keys are always `environment`.
    """

    type: Literal["secret", "public"]
    """The type of the API key.

    Use `secret` keys on your server only, and `public` keys in client-side code.
    """

    updated_at: datetime
    """The timestamp of when the API key was last updated."""

    key: Optional[str] = None
    """The API key itself, to send as the bearer token in requests to the Knock API.

    Only returned when the API key is created.
    """
