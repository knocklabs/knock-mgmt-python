# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union, Optional
from typing_extensions import Literal, TypeAlias, TypeAliasType

from .._compat import PYDANTIC_V1
from .._models import BaseModel
from .condition_group import ConditionGroup
from .workflow_sms_step import WorkflowSMSStep
from .workflow_chat_step import WorkflowChatStep
from .workflow_push_step import WorkflowPushStep
from .workflow_batch_step import WorkflowBatchStep
from .workflow_delay_step import WorkflowDelayStep
from .workflow_email_step import WorkflowEmailStep
from .workflow_fetch_step import WorkflowFetchStep
from .workflow_webhook_step import WorkflowWebhookStep
from .workflow_ai_agent_step import WorkflowAIAgentStep
from .workflow_throttle_step import WorkflowThrottleStep
from .workflow_in_app_feed_step import WorkflowInAppFeedStep
from .workflow_update_data_step import WorkflowUpdateDataStep
from .workflow_update_user_step import WorkflowUpdateUserStep
from .workflow_in_app_guide_step import WorkflowInAppGuideStep
from .workflow_update_object_step import WorkflowUpdateObjectStep
from .workflow_update_tenant_step import WorkflowUpdateTenantStep
from .workflow_wait_for_event_step import WorkflowWaitForEventStep
from .workflow_trigger_workflow_step import WorkflowTriggerWorkflowStep

__all__ = ["WorkflowStep", "WorkflowUpdateAudienceStep", "WorkflowUpdateAudienceStepSettings"]


class WorkflowUpdateAudienceStepSettings(BaseModel):
    """The settings for the update audience step."""

    action: Optional[Literal["add_to", "remove_from"]] = None
    """
    Whether to add the recipient to the audience (`add_to`) or remove them from it
    (`remove_from`). Omitted or null on a draft step.
    """

    audience_key: Optional[str] = None
    """The key of the static audience to update.

    Omitted or null on a draft step that has no audience yet.
    """


class WorkflowUpdateAudienceStep(BaseModel):
    """An update audience function step.

    Adds the workflow recipient to a static audience, or removes them from one.
    """

    ref: str
    """The reference key of the workflow step. Must be unique per workflow."""

    settings: WorkflowUpdateAudienceStepSettings
    """The settings for the update audience step."""

    type: Literal["update_audience"]
    """The type of the workflow step."""

    conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    description: Optional[str] = None
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str] = None
    """A name for the workflow step."""


if TYPE_CHECKING or not PYDANTIC_V1:
    WorkflowStep = TypeAliasType(
        "WorkflowStep",
        Union[
            WorkflowWebhookStep,
            WorkflowInAppFeedStep,
            WorkflowInAppGuideStep,
            WorkflowChatStep,
            WorkflowSMSStep,
            WorkflowPushStep,
            WorkflowEmailStep,
            WorkflowAIAgentStep,
            WorkflowDelayStep,
            WorkflowWaitForEventStep,
            WorkflowBatchStep,
            WorkflowFetchStep,
            WorkflowUpdateAudienceStep,
            WorkflowUpdateDataStep,
            WorkflowUpdateObjectStep,
            WorkflowUpdateTenantStep,
            WorkflowUpdateUserStep,
            WorkflowThrottleStep,
            "WorkflowBranchStep",
            "WorkflowRandomCohortStep",
            WorkflowTriggerWorkflowStep,
        ],
    )
else:
    WorkflowStep: TypeAlias = Union[
        WorkflowWebhookStep,
        WorkflowInAppFeedStep,
        WorkflowInAppGuideStep,
        WorkflowChatStep,
        WorkflowSMSStep,
        WorkflowPushStep,
        WorkflowEmailStep,
        WorkflowAIAgentStep,
        WorkflowDelayStep,
        WorkflowWaitForEventStep,
        WorkflowBatchStep,
        WorkflowFetchStep,
        WorkflowUpdateAudienceStep,
        WorkflowUpdateDataStep,
        WorkflowUpdateObjectStep,
        WorkflowUpdateTenantStep,
        WorkflowUpdateUserStep,
        WorkflowThrottleStep,
        "WorkflowBranchStep",
        "WorkflowRandomCohortStep",
        WorkflowTriggerWorkflowStep,
    ]

from .workflow_branch_step import WorkflowBranchStep
from .workflow_random_cohort_step import WorkflowRandomCohortStep
