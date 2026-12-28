# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["DomainListParams"]


class DomainListParams(TypedDict, total=False):
    after: str
    """The cursor to fetch entries after."""

    before: str
    """The cursor to fetch entries before."""

    limit: int
    """The number of entries to fetch per-page."""

    type: Literal["preference_center", "tracking_link"]
    """Only return domains of this type."""
