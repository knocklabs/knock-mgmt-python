# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["WarehouseDeleteResponse"]


class WarehouseDeleteResponse(BaseModel):
    """The response from archiving a warehouse."""

    result: str
    """The result of the archive operation."""
