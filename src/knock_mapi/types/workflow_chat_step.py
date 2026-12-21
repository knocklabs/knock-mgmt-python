# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .send_window import SendWindow
from .chat_template import ChatTemplate
from .condition_group import ConditionGroup
from .chat_channel_settings import ChatChannelSettings

__all__ = ["WorkflowChatStep"]


class WorkflowChatStep(BaseModel):
    """A chat step within a workflow.

    Read more in the [docs](https://docs.knock.app/designing-workflows/channel-step).
    """

    ref: str
    """The reference key of the workflow step. Must be unique per workflow."""

    template: ChatTemplate
    """A chat template."""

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

    channel_overrides: Optional[ChatChannelSettings] = None
    """Chat channel settings.

    Only used as configuration as part of a workflow channel step.
    """

    channel_type: Optional[Literal["chat"]] = None
    """The type of the channel step. Always `chat` for chat steps."""

    conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    description: Optional[str] = None
    """An arbitrary string attached to a workflow step.

    Useful for adding notes about the workflow for internal purposes.
    """

    name: Optional[str] = None
    """A name for the workflow step."""

    reply_to_conversation_id: Optional[str] = None
    """
    The ID of the conversation that holds the message in `reply_to_message_id`, for
    providers that need one, such as Microsoft Teams. Supports Liquid. Requires
    `reply_to_message_id`.
    """

    reply_to_message_id: Optional[str] = None
    """
    The ID of the parent message in an existing thread, so the message is sent as a
    threaded reply. Supports Liquid, and is usually supplied through workflow data.
    For Microsoft Teams, the activity ID of the thread's root message. Can't be
    combined with `reply_to_step_ref`.
    """

    reply_to_step_ref: Optional[str] = None
    """The `ref` of an earlier chat step in the workflow that uses the same channel.

    The message is sent as a threaded reply to the message that step delivered, to
    the same destination. Can't be combined with `reply_to_message_id` or a
    `template.settings.recipient_connection` override.
    """

    send_windows: Optional[List[SendWindow]] = None
    """A list of send window objects.

    Must include one send window object per day of the week.
    """
