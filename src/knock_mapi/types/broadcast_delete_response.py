# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["BroadcastDeleteResponse"]


class BroadcastDeleteResponse(BaseModel):
    """The response from archiving a broadcast."""

    result: str
    """The result of the archive operation."""
