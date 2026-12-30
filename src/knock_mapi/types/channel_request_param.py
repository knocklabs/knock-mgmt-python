# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Optional
from typing_extensions import Literal, TypedDict

from .condition_group_param import ConditionGroupParam

__all__ = ["ChannelRequestParam", "EnvironmentSettings"]


class EnvironmentSettings(TypedDict, total=False):
    """A channel's settings in one environment.

    Fields that are omitted are left unchanged.
    """

    channel_settings: Dict[str, object]
    """Settings for the channel's type, such as `from_address` for an email channel.

    Fields that are omitted are left unchanged.
    """

    conditions: Optional[ConditionGroupParam]
    """A group of conditions to be evaluated."""

    is_sandbox: bool
    """Whether the channel is in sandbox mode in this environment.

    Sandbox mode doesn't send messages to the provider.
    """

    provider_settings: Dict[str, object]
    """The provider's credentials and options, such as `api_key`.

    Fields that are omitted or null are left unchanged, and an empty string clears
    one. Secrets are write-only, so a secret that isn't sent keeps its stored value.
    The redacted placeholder `************` is refused. Knock-managed email and
    Slack channels refuse provider settings.
    """


class ChannelRequestParam(TypedDict, total=False):
    """A request to create or update a channel."""

    description: Optional[str]
    """An optional description of the channel's purpose or usage.

    When omitted or null on an update, the existing description is kept. An empty
    string clears it.
    """

    environment_settings: Optional[Dict[str, Optional[EnvironmentSettings]]]
    """Per-environment settings for the channel, keyed by root environment slug.

    An environment that is omitted or null is left unchanged.
    """

    name: str
    """The human-readable name of the channel.

    Required when creating a channel. When omitted or null on an update, the
    existing name is kept.
    """

    provider: str
    """
    The ID of the provider that this channel uses to deliver messages, such as
    `email_sendgrid`. Required when creating a channel, and it can't be changed
    afterward. List the providers with `listChannelProviders`.
    """

    visible_in: Optional[List[Literal["workflow", "broadcast"]]]
    """The resources where this channel is visible as a step destination.

    Defaults to both when creating a channel. When omitted or null on an update, the
    existing value is kept.
    """
