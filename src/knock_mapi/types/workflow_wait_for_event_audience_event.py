# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["WorkflowWaitForEventAudienceEvent"]


class WorkflowWaitForEventAudienceEvent(BaseModel):
    """
    An audience membership event to wait for when a recipient enters or exits an audience.
    """

    audience_key: str
    """The key of the audience to wait for membership changes."""

    event_key: Literal["enter", "exit"]
    """The audience membership transition to wait for."""

    event_type: Literal["audience"]
    """The type of event to wait for."""
