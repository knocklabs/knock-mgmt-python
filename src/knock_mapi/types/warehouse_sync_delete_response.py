# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["WarehouseSyncDeleteResponse"]


class WarehouseSyncDeleteResponse(BaseModel):
    """The response from archiving a warehouse sync."""

    result: str
    """The result of the archive operation."""
