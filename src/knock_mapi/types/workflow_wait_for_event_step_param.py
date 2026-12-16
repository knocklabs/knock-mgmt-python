# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .duration_param import DurationParam
from .condition_param import ConditionParam
from .condition_group_param import ConditionGroupParam
from .workflow_wait_for_event_audience_event_param import WorkflowWaitForEventAudienceEventParam
from .workflow_wait_for_event_integration_source_event_param import WorkflowWaitForEventIntegrationSourceEventParam

__all__ = [
    "WorkflowWaitForEventStepParam",
    "Settings",
    "SettingsUnionMember0",
    "SettingsUnionMember0MatchCondition",
    "SettingsUnionMember1",
    "SettingsUnionMember1Event",
    "SettingsUnionMember1MatchCondition",
    "SettingsUnionMember2",
    "SettingsUnionMember2Event",
    "SettingsUnionMember2MatchCondition",
    "SettingsUnionMember3",
    "SettingsUnionMember3MatchCondition",
    "SettingsUnionMember4",
    "SettingsUnionMember4Event",
    "SettingsUnionMember4MatchCondition",
]


class SettingsUnionMember0MatchCondition(TypedDict, total=False):
    conditions: Iterable[ConditionParam]
    """A list of conditions."""

    operator: Literal["and"]
    """The operator used to join the conditions in the group."""


class SettingsUnionMember0(TypedDict, total=False):
    """Settings for waiting on an integration source event."""

    event: Required[WorkflowWaitForEventIntegrationSourceEventParam]
    """An integration source event to wait for."""

    expires_after: Optional[DurationParam]
    """A duration of time, represented as a unit and a value."""

    match_conditions: Iterable[SettingsUnionMember0MatchCondition]
    """A list of condition groups the incoming event must match to resolve the wait."""

    on_match: Literal["continue", "halt"]
    """The action to take when a matching event is received."""

    on_timeout: Literal["continue", "halt"]
    """The action to take when the wait expires before a match."""


class SettingsUnionMember1Event(TypedDict, total=False):
    """A message event to wait for from a message source."""

    event_key: Required[
        Literal[
            "created",
            "queued",
            "sent",
            "not_sent",
            "delivered",
            "delivery_attempted",
            "undelivered",
            "bounced",
            "complaint",
            "read",
            "unread",
            "seen",
            "unseen",
            "archived",
            "unarchived",
            "interacted",
            "link_clicked",
        ]
    ]
    """The message lifecycle event to wait for."""

    event_type: Required[Literal["message"]]
    """The type of event to wait for."""

    source_key: Required[str]
    """The key of the message source to scope the wait to."""

    source_type: Required[Literal["workflow", "broadcast", "guide"]]
    """The type of message source to scope the wait to."""


class SettingsUnionMember1MatchCondition(TypedDict, total=False):
    conditions: Iterable[ConditionParam]
    """A list of conditions."""

    operator: Literal["and"]
    """The operator used to join the conditions in the group."""


class SettingsUnionMember1(TypedDict, total=False):
    """Settings for waiting on a message event."""

    event: Required[SettingsUnionMember1Event]
    """A message event to wait for from a message source."""

    match_conditions: Required[Iterable[SettingsUnionMember1MatchCondition]]
    """Required when waiting for a message event.

    A list of condition groups the incoming event must match to resolve the wait.
    """

    expires_after: Optional[DurationParam]
    """A duration of time, represented as a unit and a value."""

    on_match: Literal["continue", "halt"]
    """The action to take when a matching event is received."""

    on_timeout: Literal["continue", "halt"]
    """The action to take when the wait expires before a match."""


class SettingsUnionMember2Event(TypedDict, total=False):
    """
    A workflow lifecycle event to wait for from a child workflow run for the same recipient.
    """

    event_key: Required[Literal["started", "completed"]]
    """The workflow lifecycle event to wait for."""

    event_type: Required[Literal["workflow"]]
    """The type of event to wait for."""

    source_key: Required[str]
    """The key of the workflow whose lifecycle event should match this wait."""


class SettingsUnionMember2MatchCondition(TypedDict, total=False):
    conditions: Iterable[ConditionParam]
    """A list of conditions."""

    operator: Literal["and"]
    """The operator used to join the conditions in the group."""


class SettingsUnionMember2(TypedDict, total=False):
    """Settings for waiting on a workflow event."""

    event: Required[SettingsUnionMember2Event]
    """
    A workflow lifecycle event to wait for from a child workflow run for the same
    recipient.
    """

    match_conditions: Required[Iterable[SettingsUnionMember2MatchCondition]]
    """Required when waiting for a workflow event.

    A list of condition groups the incoming event must match to resolve the wait.
    """

    expires_after: Optional[DurationParam]
    """A duration of time, represented as a unit and a value."""

    on_match: Literal["continue", "halt"]
    """The action to take when a matching event is received."""

    on_timeout: Literal["continue", "halt"]
    """The action to take when the wait expires before a match."""


class SettingsUnionMember3MatchCondition(TypedDict, total=False):
    conditions: Iterable[ConditionParam]
    """A list of conditions."""

    operator: Literal["and"]
    """The operator used to join the conditions in the group."""


class SettingsUnionMember3(TypedDict, total=False):
    """Settings for waiting on an audience membership event."""

    event: Required[WorkflowWaitForEventAudienceEventParam]
    """
    An audience membership event to wait for when a recipient enters or exits an
    audience.
    """

    expires_after: Optional[DurationParam]
    """A duration of time, represented as a unit and a value."""

    match_conditions: Iterable[SettingsUnionMember3MatchCondition]
    """A list of condition groups the incoming event must match to resolve the wait."""

    on_match: Literal["continue", "halt"]
    """The action to take when a matching event is received."""

    on_timeout: Literal["continue", "halt"]
    """The action to take when the wait expires before a match."""


class SettingsUnionMember4Event(TypedDict, total=False):
    """A recipient updated event to wait for from the workflow recipient."""

    event_type: Required[Literal["recipient"]]
    """The type of event to wait for."""

    event_key: Literal["updated"]
    """Recipient lifecycle event to wait for. Always "updated" today."""


class SettingsUnionMember4MatchCondition(TypedDict, total=False):
    conditions: Iterable[ConditionParam]
    """A list of conditions."""

    operator: Literal["and"]
    """The operator used to join the conditions in the group."""


class SettingsUnionMember4(TypedDict, total=False):
    """Settings for waiting on a recipient change event."""

    event: Required[SettingsUnionMember4Event]
    """A recipient updated event to wait for from the workflow recipient."""

    expires_after: Optional[DurationParam]
    """A duration of time, represented as a unit and a value."""

    match_conditions: Iterable[SettingsUnionMember4MatchCondition]
    """A list of condition groups the incoming event must match to resolve the wait."""

    on_match: Literal["continue", "halt"]
    """The action to take when a matching event is received."""

    on_timeout: Literal["continue", "halt"]
    """The action to take when the wait expires before a match."""


Settings: TypeAlias = Union[
    SettingsUnionMember0, SettingsUnionMember1, SettingsUnionMember2, SettingsUnionMember3, SettingsUnionMember4
]


class WorkflowWaitForEventStepParam(TypedDict, total=False):
    """
    A wait for event function step that pauses a workflow until a matching event is received.
    """

    ref: Required[str]
    """The reference key of the workflow step. Must be unique per workflow."""

    settings: Required[Settings]
    """The settings for the wait for event step.

    When `event.event_type` is `message` or `workflow`, `match_conditions` is
    required.
    """

    type: Required[Literal["wait_for_event"]]
    """The type of the workflow step."""

    conditions: Optional[ConditionGroupParam]
    """A group of conditions to be evaluated."""

    description: Optional[str]
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str]
    """A name for the workflow step."""
