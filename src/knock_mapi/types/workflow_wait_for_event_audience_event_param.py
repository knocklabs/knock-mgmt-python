# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["WorkflowWaitForEventAudienceEventParam"]


class WorkflowWaitForEventAudienceEventParam(TypedDict, total=False):
    """
    An audience membership event to wait for when a recipient enters or exits an audience.
    """

    audience_key: Required[str]
    """The key of the audience to wait for membership changes."""

    event_key: Required[Literal["enter", "exit"]]
    """The audience membership transition to wait for."""

    event_type: Required[Literal["audience"]]
    """The type of event to wait for."""
