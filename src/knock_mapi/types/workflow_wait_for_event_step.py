# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel
from .duration import Duration
from .condition import Condition
from .condition_group import ConditionGroup
from .workflow_wait_for_event_audience_event import WorkflowWaitForEventAudienceEvent
from .workflow_wait_for_event_integration_source_event import WorkflowWaitForEventIntegrationSourceEvent

__all__ = [
    "WorkflowWaitForEventStep",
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


class SettingsUnionMember0MatchCondition(BaseModel):
    conditions: Optional[List[Condition]] = None
    """A list of conditions."""

    operator: Optional[Literal["and"]] = None
    """The operator used to join the conditions in the group."""


class SettingsUnionMember0(BaseModel):
    """Settings for waiting on an integration source event."""

    event: WorkflowWaitForEventIntegrationSourceEvent
    """An integration source event to wait for."""

    expires_after: Optional[Duration] = None
    """A duration of time, represented as a unit and a value."""

    match_conditions: Optional[List[SettingsUnionMember0MatchCondition]] = None
    """A list of condition groups the incoming event must match to resolve the wait."""

    on_match: Optional[Literal["continue", "halt"]] = None
    """The action to take when a matching event is received."""

    on_timeout: Optional[Literal["continue", "halt"]] = None
    """The action to take when the wait expires before a match."""


class SettingsUnionMember1Event(BaseModel):
    """A message event to wait for from a message source."""

    event_key: Literal[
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
    """The message lifecycle event to wait for."""

    event_type: Literal["message"]
    """The type of event to wait for."""

    source_key: str
    """The key of the message source to scope the wait to."""

    source_type: Literal["workflow", "broadcast", "guide"]
    """The type of message source to scope the wait to."""


class SettingsUnionMember1MatchCondition(BaseModel):
    conditions: Optional[List[Condition]] = None
    """A list of conditions."""

    operator: Optional[Literal["and"]] = None
    """The operator used to join the conditions in the group."""


class SettingsUnionMember1(BaseModel):
    """Settings for waiting on a message event."""

    event: SettingsUnionMember1Event
    """A message event to wait for from a message source."""

    match_conditions: List[SettingsUnionMember1MatchCondition]
    """Required when waiting for a message event.

    A list of condition groups the incoming event must match to resolve the wait.
    """

    expires_after: Optional[Duration] = None
    """A duration of time, represented as a unit and a value."""

    on_match: Optional[Literal["continue", "halt"]] = None
    """The action to take when a matching event is received."""

    on_timeout: Optional[Literal["continue", "halt"]] = None
    """The action to take when the wait expires before a match."""


class SettingsUnionMember2Event(BaseModel):
    """
    A workflow lifecycle event to wait for from a child workflow run for the same recipient.
    """

    event_key: Literal["started", "completed"]
    """The workflow lifecycle event to wait for."""

    event_type: Literal["workflow"]
    """The type of event to wait for."""

    source_key: str
    """The key of the workflow whose lifecycle event should match this wait."""


class SettingsUnionMember2MatchCondition(BaseModel):
    conditions: Optional[List[Condition]] = None
    """A list of conditions."""

    operator: Optional[Literal["and"]] = None
    """The operator used to join the conditions in the group."""


class SettingsUnionMember2(BaseModel):
    """Settings for waiting on a workflow event."""

    event: SettingsUnionMember2Event
    """
    A workflow lifecycle event to wait for from a child workflow run for the same
    recipient.
    """

    match_conditions: List[SettingsUnionMember2MatchCondition]
    """Required when waiting for a workflow event.

    A list of condition groups the incoming event must match to resolve the wait.
    """

    expires_after: Optional[Duration] = None
    """A duration of time, represented as a unit and a value."""

    on_match: Optional[Literal["continue", "halt"]] = None
    """The action to take when a matching event is received."""

    on_timeout: Optional[Literal["continue", "halt"]] = None
    """The action to take when the wait expires before a match."""


class SettingsUnionMember3MatchCondition(BaseModel):
    conditions: Optional[List[Condition]] = None
    """A list of conditions."""

    operator: Optional[Literal["and"]] = None
    """The operator used to join the conditions in the group."""


class SettingsUnionMember3(BaseModel):
    """Settings for waiting on an audience membership event."""

    event: WorkflowWaitForEventAudienceEvent
    """
    An audience membership event to wait for when a recipient enters or exits an
    audience.
    """

    expires_after: Optional[Duration] = None
    """A duration of time, represented as a unit and a value."""

    match_conditions: Optional[List[SettingsUnionMember3MatchCondition]] = None
    """A list of condition groups the incoming event must match to resolve the wait."""

    on_match: Optional[Literal["continue", "halt"]] = None
    """The action to take when a matching event is received."""

    on_timeout: Optional[Literal["continue", "halt"]] = None
    """The action to take when the wait expires before a match."""


class SettingsUnionMember4Event(BaseModel):
    """A recipient updated event to wait for from the workflow recipient."""

    event_type: Literal["recipient"]
    """The type of event to wait for."""

    event_key: Optional[Literal["updated"]] = None
    """Recipient lifecycle event to wait for. Always "updated" today."""


class SettingsUnionMember4MatchCondition(BaseModel):
    conditions: Optional[List[Condition]] = None
    """A list of conditions."""

    operator: Optional[Literal["and"]] = None
    """The operator used to join the conditions in the group."""


class SettingsUnionMember4(BaseModel):
    """Settings for waiting on a recipient change event."""

    event: SettingsUnionMember4Event
    """A recipient updated event to wait for from the workflow recipient."""

    expires_after: Optional[Duration] = None
    """A duration of time, represented as a unit and a value."""

    match_conditions: Optional[List[SettingsUnionMember4MatchCondition]] = None
    """A list of condition groups the incoming event must match to resolve the wait."""

    on_match: Optional[Literal["continue", "halt"]] = None
    """The action to take when a matching event is received."""

    on_timeout: Optional[Literal["continue", "halt"]] = None
    """The action to take when the wait expires before a match."""


Settings: TypeAlias = Union[
    SettingsUnionMember0, SettingsUnionMember1, SettingsUnionMember2, SettingsUnionMember3, SettingsUnionMember4
]


class WorkflowWaitForEventStep(BaseModel):
    """
    A wait for event function step that pauses a workflow until a matching event is received.
    """

    ref: str
    """The reference key of the workflow step. Must be unique per workflow."""

    settings: Settings
    """The settings for the wait for event step.

    When `event.event_type` is `message` or `workflow`, `match_conditions` is
    required.
    """

    type: Literal["wait_for_event"]
    """The type of the workflow step."""

    conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    description: Optional[str] = None
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str] = None
    """A name for the workflow step."""
