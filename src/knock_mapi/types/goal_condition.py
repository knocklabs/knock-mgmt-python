# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import TypeAlias

from .._models import BaseModel
from .condition_group import ConditionGroup
from .workflow_wait_for_event_audience_event import WorkflowWaitForEventAudienceEvent
from .workflow_wait_for_event_integration_source_event import WorkflowWaitForEventIntegrationSourceEvent

__all__ = ["GoalCondition", "Event"]

Event: TypeAlias = Union[WorkflowWaitForEventIntegrationSourceEvent, WorkflowWaitForEventAudienceEvent]


class GoalCondition(BaseModel):
    """
    A goal condition consisting of a polymorphic event and optional match conditions.
    """

    event: Event
    """The event to track. Supports integration_source and audience event types."""

    match_conditions: Optional[List[ConditionGroup]] = None
    """
    Optional list of condition groups; each group uses an operator (and/or) with
    nested conditions.
    """
