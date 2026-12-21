# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["GuideActivationURLRuleParam"]


class GuideActivationURLRuleParam(TypedDict, total=False):
    """
    A rule that allows or blocks a guide based on the pathname of the user's current URL.
    """

    argument: Required[str]
    """The value to compare the URL part with."""

    directive: Required[Literal["allow", "block"]]
    """Whether to allow or block the guide when the rule matches."""

    operator: Required[Literal["equal_to", "contains"]]
    """How to compare the URL part with the argument."""

    variable: Required[Literal["pathname"]]
    """The part of the URL to match against."""
