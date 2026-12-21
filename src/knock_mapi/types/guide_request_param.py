# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr
from .guide_step_param import GuideStepParam
from .condition_group_param import ConditionGroupParam
from .guide_activation_url_rule_param import GuideActivationURLRuleParam
from .guide_activation_url_pattern_param import GuideActivationURLPatternParam

__all__ = ["GuideRequestParam"]


class GuideRequestParam(TypedDict, total=False):
    """A request to create or update a guide."""

    channel_key: Required[str]
    """The key of the channel in which the guide exists."""

    name: Required[str]
    """A name for the guide. Must be at maximum 255 characters in length."""

    steps: Required[Iterable[GuideStepParam]]
    """A list of guide step objects in the guide."""

    activation_url_patterns: Iterable[GuideActivationURLPatternParam]
    """A list of activation url patterns that describe when the guide should be shown."""

    activation_url_rules: Iterable[GuideActivationURLRuleParam]
    """
    A list of rules on the current URL's pathname that describe when the guide
    should be shown. Can't be combined with `activation_url_patterns`.
    """

    description: Optional[str]
    """An arbitrary string attached to a guide object.

    Useful for adding notes about the guide for internal purposes. Maximum of 280
    characters allowed.
    """

    guide_audience_conditions: Optional[ConditionGroupParam]
    """A group of conditions to be evaluated."""

    scoped_per_tenant: bool
    """
    Whether engagement with the guide (seen, interacted, archived) is tracked per
    tenant rather than once per user. Only available when per-tenant guide scoping
    is enabled for the account.
    """

    tags: SequenceNotStr[str]
    """Use tags to organize resources internally within your account.

    For example, by team or product area.
    """

    target_audience_key: Optional[str]
    """The key of the target audience for the guide.

    When not set, will default to targeting all users.
    """

    target_audience_strict_tenancy: bool
    """
    Whether a user must be a member of the target audience within the current tenant
    to see the guide. Only returned when `target_audience_key` is set.
    """

    target_property_conditions: Optional[ConditionGroupParam]
    """A group of conditions to be evaluated."""
