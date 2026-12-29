# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict

from .._models import BaseModel

__all__ = ["MessageAnalyticsBreakdown"]


class MessageAnalyticsBreakdown(BaseModel):
    """Message counts keyed by the value of each attribute.

    A dimension with no messages is an empty object.
    """

    channel: Dict[str, int]
    """Message counts keyed by channel key.

    Messages sent through a channel that has since been deleted aren't counted here,
    so these counts can sum to less than the total.
    """

    channel_type: Dict[str, int]
    """Message counts keyed by channel type."""

    delivery_status: Dict[str, int]
    """Message counts keyed by delivery status."""

    engagement_status: Dict[str, int]
    """Message counts keyed by engagement status."""

    guide: Dict[str, int]
    """Message counts keyed by guide key."""

    workflow: Dict[str, int]
    """Message counts keyed by workflow key."""
