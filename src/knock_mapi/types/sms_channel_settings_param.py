# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["SMSChannelSettingsParam"]


class SMSChannelSettingsParam(TypedDict, total=False):
    """SMS channel settings.

    Only used as configuration as part of a workflow channel step.
    """

    json_overrides: Optional[str]
    """
    A JSON template for any custom overrides to merge into the API payload that is
    sent to the SMS provider. Supports liquid.
    """

    link_tracking: bool
    """Whether to track link clicks on SMS notifications."""
