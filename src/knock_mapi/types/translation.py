# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Translation"]


class Translation(BaseModel):
    """A translation object."""

    content: str
    """
    A JSON encoded string containing the key-value pairs of translation references
    and translation strings.
    """

    created_at: datetime
    """The timestamp of when the translation was created."""

    format: Literal["json", "po"]
    """
    Indicates whether content is a JSON encoded object string or a string in the PO
    format.
    """

    locale_code: str
    """The locale code for the translation object."""

    updated_at: datetime
    """The timestamp of when the translation was last updated."""

    environment: Optional[str] = None
    """The slug of the environment in which the translation exists."""

    namespace: Optional[str] = None
    """An optional namespace for the translation to help categorize your translations."""

    sha: Optional[str] = None
    """The SHA hash of the translation data."""

    tenant: Optional[str] = None
    """An optional tenant identifier to scope the translation to a specific tenant."""
