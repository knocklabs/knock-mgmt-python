# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ChatTemplate", "Settings"]


class Settings(BaseModel):
    """The settings for the chat template. Omitted when no settings are set."""

    recipient_connection: Optional[str] = None
    """
    A JSON string, which can use Liquid, that overrides where the message is
    delivered, in place of the recipient's channel data. Required for chat steps on
    a managed Slack channel unless the step sets `reply_to_step_ref`.
    """


class ChatTemplate(BaseModel):
    """A chat template."""

    json_body: Optional[str] = None
    """A JSON template for the chat notification message payload.

    Only present if not using the markdown body.
    """

    markdown_body: Optional[str] = None
    """The markdown body of the chat template. Only present if not using `json_body`."""

    settings: Optional[Settings] = None
    """The settings for the chat template. Omitted when no settings are set."""

    summary: Optional[str] = None
    """The summary of the chat template.

    Used by some chat apps in their push notifications.
    """
