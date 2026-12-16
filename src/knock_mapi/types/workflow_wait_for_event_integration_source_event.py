# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["WorkflowWaitForEventIntegrationSourceEvent"]


class WorkflowWaitForEventIntegrationSourceEvent(BaseModel):
    """An integration source event to wait for."""

    event_key: str
    """The name of the event to wait for."""

    event_type: Literal["integration_source"]
    """The type of event to wait for."""

    integration_source_key: str
    """The key of the integration source that emits the event to wait for."""

    recipient_path: Optional[str] = None
    """
    JSON path into the source event that yields the recipient user ID, for example,
    body.userId. For legacy sources, use the field name without prefixing body. When
    omitted, a default will be automatically set.
    """
