# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import datetime
from typing import List, Optional

from .._models import BaseModel
from .message_analytics_breakdown import MessageAnalyticsBreakdown

__all__ = ["AnalyticsMessagesResponse", "Series"]


class Series(BaseModel):
    """Message counts for one day."""

    count: int
    """The number of messages that day."""

    date: datetime.date
    """The day, in the response's timezone."""

    grouped_by: MessageAnalyticsBreakdown
    """Message counts keyed by the value of each attribute.

    A dimension with no messages is an empty object.
    """


class AnalyticsMessagesResponse(BaseModel):
    """
    Aggregate message counts for one environment over a time range, with a daily series.
    """

    ending_at: datetime.datetime
    """
    The end of the range that was counted, at the end of a day in `timezone` or the
    time of the request if that's sooner.
    """

    series: List[Series]
    """Message counts per day, oldest first."""

    starting_at: datetime.datetime
    """The start of the range that was counted, at the start of a day in `timezone`.

    Later than the requested start when the account's data retention window cut the
    range.
    """

    timezone: str
    """The IANA timezone used to bucket the series into days."""

    total: int
    """The number of messages in the range."""

    totals_by: MessageAnalyticsBreakdown
    """Message counts keyed by the value of each attribute.

    A dimension with no messages is an empty object.
    """

    unique_recipients: Optional[int] = None
    """The number of distinct recipients of those messages."""
