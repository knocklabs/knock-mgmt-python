# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel

__all__ = ["SchemaValidateResponse"]


class SchemaValidateResponse(BaseModel):
    """The result of validating an item schema change without saving it."""

    required_permissions: List[str]
    """The permissions the token needs to apply the change."""

    valid: bool
    """Whether the change is valid."""
