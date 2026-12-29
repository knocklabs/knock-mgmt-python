# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["AnalyticsMessageEngagement", "Messages"]


class Messages(BaseModel):
    """The number of messages that reached each engagement status at least once.

    A message read twice counts once.
    """

    archived: int
    """Messages archived."""

    interacted: int
    """Messages interacted with."""

    link_clicked: int
    """Messages with a tracked link that was clicked."""

    read: int
    """Messages read."""

    seen: int
    """Messages seen."""


class AnalyticsMessageEngagement(BaseModel):
    """Engagement with messages."""

    messages: Messages
    """The number of messages that reached each engagement status at least once.

    A message read twice counts once.
    """
