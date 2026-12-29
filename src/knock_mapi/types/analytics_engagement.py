# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["AnalyticsEngagement", "Events", "UniqueRecipients"]


class Events(BaseModel):
    """The number of engagement events of each kind."""

    archived: int
    """Messages archived."""

    interacted: int
    """Messages marked as interacted with."""

    link_clicked: int
    """Clicks on tracked links in messages."""

    read: int
    """Messages marked as read."""

    seen: int
    """Messages marked as seen."""


class UniqueRecipients(BaseModel):
    """
    The approximate number of distinct recipients with an engagement event of each kind.
    """

    archived: int
    """Messages archived."""

    interacted: int
    """Messages marked as interacted with."""

    link_clicked: int
    """Clicks on tracked links in messages."""

    read: int
    """Messages marked as read."""

    seen: int
    """Messages marked as seen."""


class AnalyticsEngagement(BaseModel):
    """Message engagement, as event counts and as approximate unique recipients."""

    events: Events
    """The number of engagement events of each kind."""

    unique_recipients: UniqueRecipients
    """
    The approximate number of distinct recipients with an engagement event of each
    kind.
    """
