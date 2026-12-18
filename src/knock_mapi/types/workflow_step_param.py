# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import TYPE_CHECKING, Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict, TypeAliasType

from .._compat import PYDANTIC_V1
from .condition_group_param import ConditionGroupParam
from .workflow_sms_step_param import WorkflowSMSStepParam
from .workflow_chat_step_param import WorkflowChatStepParam
from .workflow_push_step_param import WorkflowPushStepParam
from .workflow_batch_step_param import WorkflowBatchStepParam
from .workflow_delay_step_param import WorkflowDelayStepParam
from .workflow_email_step_param import WorkflowEmailStepParam
from .workflow_fetch_step_param import WorkflowFetchStepParam
from .workflow_webhook_step_param import WorkflowWebhookStepParam
from .workflow_ai_agent_step_param import WorkflowAIAgentStepParam
from .workflow_throttle_step_param import WorkflowThrottleStepParam
from .workflow_in_app_feed_step_param import WorkflowInAppFeedStepParam
from .workflow_update_data_step_param import WorkflowUpdateDataStepParam
from .workflow_update_user_step_param import WorkflowUpdateUserStepParam
from .workflow_in_app_guide_step_param import WorkflowInAppGuideStepParam
from .workflow_update_object_step_param import WorkflowUpdateObjectStepParam
from .workflow_update_tenant_step_param import WorkflowUpdateTenantStepParam
from .workflow_wait_for_event_step_param import WorkflowWaitForEventStepParam
from .workflow_trigger_workflow_step_param import WorkflowTriggerWorkflowStepParam

__all__ = ["WorkflowStepParam", "WorkflowUpdateAudienceStep", "WorkflowUpdateAudienceStepSettings"]


class WorkflowUpdateAudienceStepSettings(TypedDict, total=False):
    """The settings for the update audience step."""

    action: Optional[Literal["add_to", "remove_from"]]
    """
    Whether to add the recipient to the audience (`add_to`) or remove them from it
    (`remove_from`). Omitted or null on a draft step.
    """

    audience_key: Optional[str]
    """The key of the static audience to update.

    Omitted or null on a draft step that has no audience yet.
    """


class WorkflowUpdateAudienceStep(TypedDict, total=False):
    """An update audience function step.

    Adds the workflow recipient to a static audience, or removes them from one.
    """

    ref: Required[str]
    """The reference key of the workflow step. Must be unique per workflow."""

    settings: Required[WorkflowUpdateAudienceStepSettings]
    """The settings for the update audience step."""

    type: Required[Literal["update_audience"]]
    """The type of the workflow step."""

    conditions: Optional[ConditionGroupParam]
    """A group of conditions to be evaluated."""

    description: Optional[str]
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str]
    """A name for the workflow step."""


if TYPE_CHECKING or not PYDANTIC_V1:
    WorkflowStepParam = TypeAliasType(
        "WorkflowStepParam",
        Union[
            WorkflowWebhookStepParam,
            WorkflowInAppFeedStepParam,
            WorkflowInAppGuideStepParam,
            WorkflowChatStepParam,
            WorkflowSMSStepParam,
            WorkflowPushStepParam,
            WorkflowEmailStepParam,
            WorkflowAIAgentStepParam,
            WorkflowDelayStepParam,
            WorkflowWaitForEventStepParam,
            WorkflowBatchStepParam,
            WorkflowFetchStepParam,
            WorkflowUpdateAudienceStep,
            WorkflowUpdateDataStepParam,
            WorkflowUpdateObjectStepParam,
            WorkflowUpdateTenantStepParam,
            WorkflowUpdateUserStepParam,
            WorkflowThrottleStepParam,
            "WorkflowBranchStepParam",
            "WorkflowRandomCohortStepParam",
            WorkflowTriggerWorkflowStepParam,
        ],
    )
else:
    WorkflowStepParam: TypeAlias = Union[
        WorkflowWebhookStepParam,
        WorkflowInAppFeedStepParam,
        WorkflowInAppGuideStepParam,
        WorkflowChatStepParam,
        WorkflowSMSStepParam,
        WorkflowPushStepParam,
        WorkflowEmailStepParam,
        WorkflowAIAgentStepParam,
        WorkflowDelayStepParam,
        WorkflowWaitForEventStepParam,
        WorkflowBatchStepParam,
        WorkflowFetchStepParam,
        WorkflowUpdateAudienceStep,
        WorkflowUpdateDataStepParam,
        WorkflowUpdateObjectStepParam,
        WorkflowUpdateTenantStepParam,
        WorkflowUpdateUserStepParam,
        WorkflowThrottleStepParam,
        "WorkflowBranchStepParam",
        "WorkflowRandomCohortStepParam",
        WorkflowTriggerWorkflowStepParam,
    ]

from .workflow_branch_step_param import WorkflowBranchStepParam
from .workflow_random_cohort_step_param import WorkflowRandomCohortStepParam
