# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .domain import Domain
from .._models import BaseModel

__all__ = ["DomainUpdateResponse"]


class DomainUpdateResponse(BaseModel):
    """Wraps the Domain response under the `domain` key."""

    domain: Domain
    """A custom domain on the account.

    Every type has the same fields; a field the type doesn't use is null.
    """
