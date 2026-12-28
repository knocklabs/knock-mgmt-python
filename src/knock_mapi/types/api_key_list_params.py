# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["APIKeyListParams"]


class APIKeyListParams(TypedDict, total=False):
    after: str
    """The cursor to fetch entries after."""

    before: str
    """The cursor to fetch entries before."""

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    limit: int
    """The number of entries to fetch per-page."""

    type: Literal["secret", "public"]
    """Filter API keys by type: `secret` or `public`."""
