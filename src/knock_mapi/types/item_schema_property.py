# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ItemSchemaProperty"]


class ItemSchemaProperty(BaseModel):
    """A property definition within an item schema."""

    key: str
    """The property key."""

    description: Optional[str] = None
    """The description of the property."""

    item_type: Optional[str] = None
    """The referenced item type when the property stores an item reference."""

    preview_text: Optional[str] = None
    """The property preview text."""

    type: Optional[str] = None
    """The primitive or referenced item type for the property."""

    visible: Optional[bool] = None
    """Whether the property is visible in the schema management UI."""
