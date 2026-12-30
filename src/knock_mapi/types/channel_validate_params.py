# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .channel_request_param import ChannelRequestParam

__all__ = ["ChannelValidateParams"]


class ChannelValidateParams(TypedDict, total=False):
    channel: Required[ChannelRequestParam]
    """A request to create or update a channel."""
