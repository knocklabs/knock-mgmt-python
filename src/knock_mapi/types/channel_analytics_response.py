# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from .._models import BaseModel
from .analytics_message_counts import AnalyticsMessageCounts
from .analytics_message_engagement import AnalyticsMessageEngagement

__all__ = ["ChannelAnalyticsResponse"]


class ChannelAnalyticsResponse(BaseModel):
    """
    Message and engagement counts for the messages sent through one channel in an environment over a time range.
    """

    ending_at: datetime
    """
    The end of the range that was counted: the end of the hour that the requested
    end falls in, or now if that's sooner.
    """

    engagement: AnalyticsMessageEngagement
    """Engagement with messages."""

    messages: AnalyticsMessageCounts
    """The number of message status events of each kind."""

    starting_at: datetime
    """The start of the range that was counted, on the hour.

    Later than the requested start when the account's data retention window cut the
    range.
    """
