# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["ChatTemplateParam", "Settings"]


class Settings(TypedDict, total=False):
    """The settings for the chat template. Omitted when no settings are set."""

    recipient_connection: Optional[str]
    """
    A JSON string, which can use Liquid, that overrides where the message is
    delivered, in place of the recipient's channel data. Required for chat steps on
    a managed Slack channel unless the step sets `reply_to_step_ref`.
    """


class ChatTemplateParam(TypedDict, total=False):
    """A chat template."""

    json_body: Optional[str]
    """A JSON template for the chat notification message payload.

    Only present if not using the markdown body.
    """

    markdown_body: str
    """The markdown body of the chat template. Only present if not using `json_body`."""

    settings: Settings
    """The settings for the chat template. Omitted when no settings are set."""

    summary: str
    """The summary of the chat template.

    Used by some chat apps in their push notifications.
    """
