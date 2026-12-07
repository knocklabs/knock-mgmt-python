# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .condition_group_param import ConditionGroupParam
from .workflow_wait_for_event_audience_event_param import WorkflowWaitForEventAudienceEventParam

__all__ = ["ExitCriteriaItemsParam", "Event", "EventGoalCompletedEvent", "EventExitCriteriaIntegrationSourceEvent"]


class EventGoalCompletedEvent(TypedDict, total=False):
    """The workflow's attached goal completed."""

    event_type: Required[Literal["goal_completed"]]
    """The type of event."""


class EventExitCriteriaIntegrationSourceEvent(TypedDict, total=False):
    """An integration source event that exits the run."""

    event_key: Required[str]
    """The name of the event."""

    event_type: Required[Literal["integration_source"]]
    """The type of event."""

    integration_source_key: Required[str]
    """The key of the integration source that emits the event."""

    recipient_path: Required[str]
    """
    JSON path into the source event that yields the recipient user ID, for example,
    body.userId. For legacy sources, use the field name without prefixing body.
    """


Event: TypeAlias = Union[
    EventGoalCompletedEvent, EventExitCriteriaIntegrationSourceEvent, WorkflowWaitForEventAudienceEventParam
]


class ExitCriteriaItemsParam(TypedDict, total=False):
    """A goal condition: an event plus, for a source event, optional match conditions."""

    event: Required[Event]
    """The event to track. Supports goal_completed, integration_source, and audience."""

    match_conditions: Iterable[ConditionGroupParam]
    """Optional list of condition groups.

    The rule matches when any group matches, and a group matches when all of its
    conditions match. Only for integration_source. Must be empty for goal_completed
    and audience.
    """
