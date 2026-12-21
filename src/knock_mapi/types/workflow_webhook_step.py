# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .send_window import SendWindow
from .condition_group import ConditionGroup
from .webhook_template import WebhookTemplate

__all__ = ["WorkflowWebhookStep"]


class WorkflowWebhookStep(BaseModel):
    """A webhook step within a workflow to send an HTTP request to a generic channel.

    Read more in the [docs](https://docs.knock.app/designing-workflows/channel-step).
    """

    ref: str
    """The reference key of the workflow step. Must be unique per workflow."""

    template: WebhookTemplate
    """A webhook template.

    By default, a webhook step will use the request settings you configured in your
    webhook channel. You can override this as you see fit on a per-step basis.
    """

    type: Literal["channel"]
    """The type of the workflow step."""

    channel_group_key: Optional[str] = None
    """
    The key of the channel group to which the channel step will be sending a
    notification. Either `channel_key` or `channel_group_key` must be provided, but
    not both.
    """

    channel_key: Optional[str] = None
    """
    The key of a specific configured channel instance (e.g., 'knock-email',
    'postmark', 'sendgrid-marketing') to send the notification through. Either
    `channel_key` or `channel_group_key` must be provided, but not both.
    """

    channel_type: Optional[Literal["http"]] = None
    """The type of the channel step. Always `http` for webhook steps."""

    conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    data_input_values_str: Optional[str] = None
    """A JSON string of input values for this step.

    Validated against the input schema of the step's channel.
    """

    description: Optional[str] = None
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str] = None
    """A name for the workflow step."""

    send_windows: Optional[List[SendWindow]] = None
    """A list of send window objects.

    Must include one send window object per day of the week.
    """
