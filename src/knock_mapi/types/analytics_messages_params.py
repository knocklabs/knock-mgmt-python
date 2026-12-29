# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["AnalyticsMessagesParams"]


class AnalyticsMessagesParams(TypedDict, total=False):
    branch: str
    """The slug of a branch to use.

    When `environment` is omitted, the branch is resolved from Development after the
    account default is injected. When `environment` is supplied, it must be
    `"development"`.
    """

    broadcast: Union[str, SequenceNotStr[str]]
    """Only count messages from these broadcasts, by broadcast key.

    Can't be combined with `workflow`. Accepts one value or an array of up to 50.
    """

    channel: Union[str, SequenceNotStr[str]]
    """Only count messages sent through these channels, by channel key.

    Archived channels with the key are included. Accepts one value or an array of up
    to 50.
    """

    channel_type: Union[
        Literal["email", "in_app_feed", "push", "sms", "chat", "in_app_guide"],
        List[Literal["email", "in_app_feed", "push", "sms", "chat", "in_app_guide"]],
    ]
    """Only count messages sent through these channel types.

    Accepts one value or an array of up to 50.
    """

    delivery_status: Union[
        Literal["sent", "delivered", "delivery_attempted", "undelivered", "not_sent", "bounced"],
        List[Literal["sent", "delivered", "delivery_attempted", "undelivered", "not_sent", "bounced"]],
    ]
    """Only count messages with these delivery statuses.

    With this filter, counts are of delivery status events on the day each happened,
    and the engagement status breakdown is empty. Accepts one value or an array of
    up to 50.
    """

    ending_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The end of the range, as an RFC 3339 timestamp. Defaults to now."""

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    guide: Union[str, SequenceNotStr[str]]
    """Only count messages from these guides, by guide key.

    Accepts one value or an array of up to 50.
    """

    starting_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """The start of the range, as an RFC 3339 timestamp.

    Defaults to 14 days before `ending_at`.
    """

    tenant: Union[str, SequenceNotStr[str]]
    """Only count messages sent within these tenants, by tenant id.

    Accepts one value or an array of up to 50.
    """

    timezone: str
    """The IANA timezone used to bucket counts into days. Defaults to UTC."""

    workflow: Union[str, SequenceNotStr[str]]
    """Only count messages from these workflows, by workflow key.

    Can't be combined with `broadcast`. Accepts one value or an array of up to 50.
    """
