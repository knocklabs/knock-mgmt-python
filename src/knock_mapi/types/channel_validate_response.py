# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .channel import Channel
from .._models import BaseModel

__all__ = ["ChannelValidateResponse"]


class ChannelValidateResponse(BaseModel):
    """Wraps the Channel response under the `channel` key."""

    channel: Channel
    """A configured channel, which is a way to route messages to a provider."""
