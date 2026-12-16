# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Required, TypeAlias, TypedDict

from .condition_group_param import ConditionGroupParam
from .workflow_wait_for_event_audience_event_param import WorkflowWaitForEventAudienceEventParam
from .workflow_wait_for_event_integration_source_event_param import WorkflowWaitForEventIntegrationSourceEventParam

__all__ = ["GoalConditionParam", "Event"]

Event: TypeAlias = Union[WorkflowWaitForEventIntegrationSourceEventParam, WorkflowWaitForEventAudienceEventParam]


class GoalConditionParam(TypedDict, total=False):
    """
    A goal condition consisting of a polymorphic event and optional match conditions.
    """

    event: Required[Event]
    """The event to track. Supports integration_source and audience event types."""

    match_conditions: Iterable[ConditionGroupParam]
    """
    Optional list of condition groups; each group uses an operator (and/or) with
    nested conditions.
    """
