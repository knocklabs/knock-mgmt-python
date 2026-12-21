# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["GuideActivationURLRule"]


class GuideActivationURLRule(BaseModel):
    """
    A rule that allows or blocks a guide based on the pathname of the user's current URL.
    """

    argument: str
    """The value to compare the URL part with."""

    directive: Literal["allow", "block"]
    """Whether to allow or block the guide when the rule matches."""

    operator: Literal["equal_to", "contains"]
    """How to compare the URL part with the argument."""

    variable: Literal["pathname"]
    """The part of the URL to match against."""
