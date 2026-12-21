# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .guide_step import GuideStep
from .condition_group import ConditionGroup
from .guide_activation_url_rule import GuideActivationURLRule
from .guide_activation_url_pattern import GuideActivationURLPattern

__all__ = ["Guide"]


class Guide(BaseModel):
    """
    A guide defines an in-app guide that can be displayed to users based on priority and other conditions.
    """

    active: bool
    """Whether the guide is active."""

    created_at: datetime
    """The timestamp of when the guide was created."""

    environment: str
    """The slug of the environment in which the guide exists."""

    key: str
    """The unique key string for the guide object.

    Must be at minimum 3 characters and at maximum 255 characters in length. Must be
    in the format of ^[a-z0-9_-]+$.
    """

    name: str
    """A name for the guide. Must be at maximum 255 characters in length."""

    sha: str
    """The SHA hash of the guide."""

    updated_at: datetime
    """The timestamp of when the guide was last updated."""

    activation_url_patterns: Optional[List[GuideActivationURLPattern]] = None
    """A list of activation url patterns that describe when the guide should be shown."""

    activation_url_rules: Optional[List[GuideActivationURLRule]] = None
    """
    A list of rules on the current URL's pathname that describe when the guide
    should be shown. Can't be combined with `activation_url_patterns`.
    """

    active_from: Optional[datetime] = None
    """
    The time the guide is scheduled to become active, set by activating the guide
    with a `from` time. (read-only).
    """

    active_until: Optional[datetime] = None
    """
    The time the guide is scheduled to become inactive, set by activating the guide
    with an `until` time. (read-only).
    """

    channel_key: Optional[str] = None
    """The key of the channel in which the guide exists."""

    description: Optional[str] = None
    """An arbitrary string attached to a guide object.

    Useful for adding notes about the guide for internal purposes. Maximum of 280
    characters allowed.
    """

    guide_audience_conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    scoped_per_tenant: Optional[bool] = None
    """
    Whether engagement with the guide (seen, interacted, archived) is tracked per
    tenant rather than once per user. Only available when per-tenant guide scoping
    is enabled for the account.
    """

    semver: Optional[str] = None
    """The semver of the guide."""

    steps: Optional[List[GuideStep]] = None
    """A list of guide step objects in the guide."""

    tags: Optional[List[str]] = None
    """Use tags to organize resources internally within your account.

    For example, by team or product area.
    """

    target_audience_key: Optional[str] = None
    """The key of the target audience for the guide.

    When not set, will default to targeting all users.
    """

    target_audience_strict_tenancy: Optional[bool] = None
    """
    Whether a user must be a member of the target audience within the current tenant
    to see the guide. Only returned when `target_audience_key` is set.
    """

    target_property_conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    type: Optional[str] = None
    """The type of the guide.

    This is derived from the message type of the guide steps.
    """

    valid: Optional[bool] = None
    """Whether the guide is valid."""
