# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["GuideGroupDisplayIntervalParam"]


class GuideGroupDisplayIntervalParam(TypedDict, total=False):
    """
    How long to wait after one throttled guide is shown before showing the next, as a unit and a value.
    """

    unit: Required[Literal["minutes", "hours", "days"]]
    """The unit of time."""

    value: Required[int]
    """The number of units. Must be greater than 0."""
