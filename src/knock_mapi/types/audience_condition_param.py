# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["AudienceConditionParam"]


class AudienceConditionParam(TypedDict, total=False):
    """A condition to evaluate for audience membership."""

    operator: Required[
        Literal[
            "equal_to",
            "not_equal_to",
            "greater_than",
            "less_than",
            "greater_than_or_equal_to",
            "less_than_or_equal_to",
            "contains",
            "not_contains",
            "contains_all",
            "not_contains_all",
            "is_timestamp_before",
            "is_timestamp_on_or_after",
            "is_timestamp_between",
            "is_between",
            "empty",
            "not_empty",
            "exists",
            "not_exists",
            "is_timestamp",
            "is_timestamp_before_now",
            "is_timestamp_on_or_after_now",
            "is_audience_member",
            "is_not_audience_member",
        ]
    ]
    """The operator to use when evaluating the condition.

    `is_audience_member` and `is_not_audience_member` can't be used when creating or
    updating an audience.
    """

    property: Required[str]
    """The property to be evaluated.

    Properties are dynamic values using path expressions like `recipient.plan` or
    `recipient.created_at`.
    """

    argument: Optional[str]
    """The argument to compare against.

    Can be a static value (string, number, boolean) or a dynamic path expression.
    For `is_timestamp_between`, a JSON object with ISO 8601 `start` and `end`
    datetimes, where `start` is before `end`.
    """
