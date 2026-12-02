# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .warehouse import Warehouse

__all__ = ["WarehouseUpdateResponse"]


class WarehouseUpdateResponse(BaseModel):
    """Wraps the Warehouse response under the `warehouse` key."""

    warehouse: Warehouse
    """A warehouse is one database in your data warehouse that Knock reads from.

    Warehouses belong to the project and are shared by every environment.
    """
