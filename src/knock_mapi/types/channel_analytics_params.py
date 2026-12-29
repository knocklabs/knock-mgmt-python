# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ChannelAnalyticsParams"]


class ChannelAnalyticsParams(TypedDict, total=False):
    branch: str
    """The slug of a branch to use.

    When `environment` is omitted, the branch is resolved from Development after the
    account default is injected. When `environment` is supplied, it must be
    `"development"`.
    """

    ending_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The end of the range, as an RFC 3339 timestamp. Defaults to now."""

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    starting_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The start of the range, as an RFC 3339 timestamp.

    Defaults to the start of the UTC day 14 days before `ending_at`.
    """
