# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel
from .channel_provider import ChannelProvider

__all__ = ["ChannelProviderListResponse"]


class ChannelProviderListResponse(BaseModel):
    """Channel providers available for creating channels."""

    entries: List[ChannelProvider]
    """Channel providers."""
