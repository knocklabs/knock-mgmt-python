# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel
from .condition_group import ConditionGroup
from .workflow_wait_for_event_audience_event import WorkflowWaitForEventAudienceEvent

__all__ = ["ExitCriteriaItems", "Event", "EventGoalCompletedEvent", "EventExitCriteriaIntegrationSourceEvent"]


class EventGoalCompletedEvent(BaseModel):
    """The workflow's attached goal completed."""

    event_type: Literal["goal_completed"]
    """The type of event."""


class EventExitCriteriaIntegrationSourceEvent(BaseModel):
    """An integration source event that exits the run."""

    event_key: str
    """The name of the event."""

    event_type: Literal["integration_source"]
    """The type of event."""

    integration_source_key: str
    """The key of the integration source that emits the event."""

    recipient_path: str
    """
    JSON path into the source event that yields the recipient user ID, for example,
    body.userId. For legacy sources, use the field name without prefixing body.
    """


Event: TypeAlias = Union[
    EventGoalCompletedEvent, EventExitCriteriaIntegrationSourceEvent, WorkflowWaitForEventAudienceEvent
]


class ExitCriteriaItems(BaseModel):
    """A goal condition: an event plus, for a source event, optional match conditions."""

    event: Event
    """The event to track. Supports goal_completed, integration_source, and audience."""

    match_conditions: Optional[List[ConditionGroup]] = None
    """Optional list of condition groups.

    The rule matches when any group matches, and a group matches when all of its
    conditions match. Only for integration_source. Must be empty for goal_completed
    and audience.
    """
