# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .item_schema_property import ItemSchemaProperty

__all__ = ["ItemSchema"]


class ItemSchema(BaseModel):
    """A managed schema configuration for users, tenants, or objects."""

    item_type: Literal["user", "tenant", "object"]
    """The item type the schema applies to."""

    properties: List[ItemSchemaProperty]
    """The managed properties for the schema."""

    item_id: Optional[str] = None
    """The object collection key. Only present for object schemas."""
