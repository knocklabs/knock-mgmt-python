# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .condition_group_param import ConditionGroupParam
from .workflow_wait_for_event_audience_event_param import WorkflowWaitForEventAudienceEventParam

__all__ = ["GoalConditionParam", "Event", "EventWorkflowWaitForEventIntegrationSourceEvent"]


class EventWorkflowWaitForEventIntegrationSourceEvent(TypedDict, total=False):
    """An integration source event to wait for."""

    event_key: Required[str]
    """The name of the event to wait for."""

    event_type: Required[Literal["integration_source"]]
    """The type of event to wait for."""

    integration_source_key: Required[str]
    """The key of the integration source that emits the event to wait for."""

    recipient_path: Optional[str]
    """
    JSON path into the source event that yields the recipient user ID, for example,
    body.userId. For legacy sources, use the field name without prefixing body. When
    omitted, a default will be automatically set.
    """


Event: TypeAlias = Union[EventWorkflowWaitForEventIntegrationSourceEvent, WorkflowWaitForEventAudienceEventParam]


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
