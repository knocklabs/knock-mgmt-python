# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .item_schema import ItemSchema

__all__ = ["SchemaRetrieveResponse"]


class SchemaRetrieveResponse(BaseModel):
    """Wraps the ItemSchema response under the `schema` key."""

    schema_: ItemSchema = FieldInfo(alias="schema")
    """A managed schema configuration for users, tenants, or objects."""
