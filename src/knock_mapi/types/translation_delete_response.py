# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["TranslationDeleteResponse"]


class TranslationDeleteResponse(BaseModel):
    """The response from archiving a translation."""

    result: str
    """The result of the archive operation."""
