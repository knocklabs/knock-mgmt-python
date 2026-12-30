# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["MessageTypeDeleteResponse"]


class MessageTypeDeleteResponse(BaseModel):
    """The response from archiving a message type."""

    result: str
    """The result of the archive operation."""
