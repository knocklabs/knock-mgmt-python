# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["APIKeyCreateParams"]


class APIKeyCreateParams(TypedDict, total=False):
    name: Required[str]
    """A name that helps you recognize the API key."""

    type: Required[Literal["secret", "public"]]
    """The type of API key to create.

    Use `secret` keys on your server only, and `public` keys in client-side code.
    """

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""
