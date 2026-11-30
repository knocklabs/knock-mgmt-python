# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["PartialDeleteResponse"]


class PartialDeleteResponse(BaseModel):
    """The response from archiving a partial."""

    result: str
    """The result of the archive operation."""
