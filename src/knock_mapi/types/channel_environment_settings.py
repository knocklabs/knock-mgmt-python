# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional

from .._models import BaseModel
from .condition_group import ConditionGroup

__all__ = ["ChannelEnvironmentSettings", "ProviderSecrets"]


class ProviderSecrets(BaseModel):
    set: bool
    """Whether the secret has a value."""


class ChannelEnvironmentSettings(BaseModel):
    """Environment-specific settings for a channel."""

    id: str
    """The unique identifier for these environment settings."""

    is_sandbox: bool
    """Whether the channel is in sandbox mode for this environment.

    Sandbox mode may prevent actual message delivery.
    """

    is_valid: bool
    """
    Whether the channel configuration is valid and ready to send messages in this
    environment.
    """

    channel_settings: Optional[Dict[str, object]] = None
    """Channel-type-specific settings (e.g., from_address for email).

    Structure varies by channel type.
    """

    conditions: Optional[ConditionGroup] = None
    """A group of conditions to be evaluated."""

    provider_secrets: Optional[Dict[str, ProviderSecrets]] = None
    """
    Whether each of the provider's secrets is set, keyed by the secret's field in
    `provider_settings`.
    """

    provider_settings: Optional[Dict[str, object]] = None
    """Provider-specific settings (e.g., API keys, credentials).

    Structure varies by provider. Secrets are write-only and return as null, unless
    they are only a Liquid variable such as `{{ vars.api_key }}`.
    """
