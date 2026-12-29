# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["AnalyticsMessageCounts"]


class AnalyticsMessageCounts(BaseModel):
    """The number of message status events of each kind."""

    bounced: int
    """Messages that bounced."""

    created: int
    """Messages created."""

    delivered: int
    """Messages the provider reported as delivered."""

    not_sent: int
    """Messages that weren't sent because the channel is in sandbox mode."""

    sent: int
    """Messages sent to the provider."""

    undelivered: int
    """Messages the provider reported as undelivered."""
