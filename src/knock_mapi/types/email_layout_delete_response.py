# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["EmailLayoutDeleteResponse"]


class EmailLayoutDeleteResponse(BaseModel):
    """The response from archiving an email layout."""

    result: str
    """The result of the archive operation."""
