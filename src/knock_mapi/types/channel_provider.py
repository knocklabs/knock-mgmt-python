# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ChannelProvider", "Setting"]


class Setting(BaseModel):
    """A setting a channel provider takes in a channel's environment settings."""

    default: object
    """
    The value the setting takes when a channel doesn't set it, or null when it has
    no default.
    """

    enum: Optional[List[str]] = None
    """The values the setting accepts, or null when it accepts any value."""

    name: str
    """The setting's key in a channel's provider settings."""

    required: bool
    """Whether the provider always requires the setting."""

    secret: bool
    """Whether the setting is a secret.

    Secret values are write-only and never returned.
    """

    type: Literal["string", "boolean", "integer", "number", "object", "array"]
    """The JSON type of the setting's value."""


class ChannelProvider(BaseModel):
    """A channel provider, with the settings it takes."""

    id: str
    """The provider's id, used as a channel's `provider`."""

    channel_type: Literal["email", "in_app", "in_app_feed", "in_app_guide", "sms", "push", "chat", "http"]
    """The type of channel the provider sends messages through."""

    name: str
    """The provider's display name."""

    settings: List[Setting]
    """The settings the provider takes in a channel's environment settings."""
