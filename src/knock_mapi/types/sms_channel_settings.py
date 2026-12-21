# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["SMSChannelSettings"]


class SMSChannelSettings(BaseModel):
    """SMS channel settings.

    Only used as configuration as part of a workflow channel step.
    """

    json_overrides: Optional[str] = None
    """
    A JSON template for any custom overrides to merge into the API payload that is
    sent to the SMS provider. Supports liquid.
    """

    link_tracking: Optional[bool] = None
    """Whether to track link clicks on SMS notifications."""
