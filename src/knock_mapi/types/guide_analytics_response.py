# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime

from .._models import BaseModel

__all__ = ["GuideAnalyticsResponse", "Engagement", "EngagementMessages"]


class EngagementMessages(BaseModel):
    """
    The approximate number of the guide's messages that reached each engagement status at least once. A message seen twice counts once.
    """

    archived: int
    """Messages archived."""

    interacted: int
    """Messages interacted with."""

    seen: int
    """Messages seen."""


class Engagement(BaseModel):
    """Engagement with the guide's messages."""

    messages: EngagementMessages
    """
    The approximate number of the guide's messages that reached each engagement
    status at least once. A message seen twice counts once.
    """


class GuideAnalyticsResponse(BaseModel):
    """
    The audience size and engagement counts for one guide in an environment over a time range.
    """

    audience_count: int
    """
    The number of users the guide targets at the time of the request, whatever the
    range: the members of its target audience, or every user in the environment when
    it has none.
    """

    ending_at: datetime
    """
    The end of the range that was counted: the end of the hour that the requested
    end falls in, or now if that's sooner.
    """

    engagement: Engagement
    """Engagement with the guide's messages."""

    starting_at: datetime
    """The start of the range that was counted, on the hour.

    Later than the requested start when the account's data retention window cut the
    range.
    """
