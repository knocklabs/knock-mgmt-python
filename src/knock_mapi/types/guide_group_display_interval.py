# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["GuideGroupDisplayInterval"]


class GuideGroupDisplayInterval(BaseModel):
    """
    How long to wait after one throttled guide is shown before showing the next, as a unit and a value.
    """

    unit: Literal["minutes", "hours", "days"]
    """The unit of time."""

    value: int
    """The number of units. Must be greater than 0."""
