# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["ItemSchemaPropertyParam"]


class ItemSchemaPropertyParam(TypedDict, total=False):
    """A property definition within an item schema."""

    key: Required[str]
    """The property key."""

    description: Optional[str]
    """The description of the property."""

    item_type: Optional[str]
    """The referenced item type when the property stores an item reference."""

    preview_text: Optional[str]
    """The property preview text."""

    type: Optional[str]
    """The primitive or referenced item type for the property."""

    visible: bool
    """Whether the property is visible in the schema management UI."""
