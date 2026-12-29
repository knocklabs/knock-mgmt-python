# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from .._models import BaseModel
from .analytics_message_counts import AnalyticsMessageCounts
from .analytics_message_engagement import AnalyticsMessageEngagement

__all__ = ["BroadcastAnalyticsResponse", "Runs"]


class Runs(BaseModel):
    """The number of workflow runs the broadcast triggered, one per recipient."""

    triggered: int
    """Runs triggered, whatever their outcome."""


class BroadcastAnalyticsResponse(BaseModel):
    """
    Recipient, run, message and engagement counts for one sent broadcast, over all of its messages since it was sent.
    """

    engagement: AnalyticsMessageEngagement
    """Engagement with messages."""

    messages: AnalyticsMessageCounts
    """The number of message status events of each kind."""

    runs: Runs
    """The number of workflow runs the broadcast triggered, one per recipient."""

    sent_at: datetime
    """When the broadcast was sent."""

    unique_recipients: int
    """The number of distinct recipients the broadcast's messages went to.

    A recipient who got messages in two tenants counts twice.
    """
