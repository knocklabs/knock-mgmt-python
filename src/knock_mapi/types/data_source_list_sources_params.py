# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

__all__ = ["DataSourceListSourcesParams"]


class DataSourceListSourcesParams(TypedDict, total=False):
    after: str
    """The cursor to fetch entries after."""

    annotate: bool
    """Whether to annotate the resource. Only used in the Knock CLI."""

    before: str
    """The cursor to fetch entries before."""

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    include: List[Literal["environment_settings"]]
    """Associated resources to include in each source. Accepts `environment_settings`."""

    limit: int
    """The number of entries to fetch per-page."""
