# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .item_schema_property_param import ItemSchemaPropertyParam

__all__ = ["ItemSchemaRequestParam"]


class ItemSchemaRequestParam(TypedDict, total=False):
    """The item schema properties to change.

    Properties that aren't listed are left unchanged.
    """

    properties: Required[Iterable[ItemSchemaPropertyParam]]
    """The properties to add or update, matched by `key`."""
