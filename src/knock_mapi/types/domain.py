# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Domain", "DNSRecord"]


class DNSRecord(BaseModel):
    """A DNS record to publish for a custom domain."""

    name: str
    """The fully qualified record name."""

    type: str
    """The record type, such as `CNAME`."""

    value: str
    """The record's value."""


class Domain(BaseModel):
    """A custom domain on the account.

    Every type has the same fields; a field the type doesn't use is null.
    """

    created_at: datetime
    """The timestamp of when the domain was created."""

    dns_records: List[DNSRecord]
    """The DNS records to publish so the domain can be verified."""

    domain: str
    """The domain's hostname, which identifies it within the account."""

    environments: List[str]
    """The slugs of the environments in this project the domain is active in.

    Only verified domains can be active.
    """

    link_types: Optional[List[Literal["longlink", "shortlink", "tracking_pixel"]]] = None
    """For a tracking link domain, the kinds of tracking it serves.

    Null for other types.
    """

    status: Literal["not_started", "pending", "verified", "failed"]
    """Where the domain is in verification.

    `pending` while Knock checks its DNS records.
    """

    status_reason: Optional[str] = None
    """Why the last verification failed, if it did."""

    type: Literal["preference_center", "tracking_link"]
    """What the domain is used for.

    `preference_center` serves the Knock-hosted preference center; `tracking_link`
    serves tracked links and open pixels in messages.
    """

    updated_at: datetime
    """The timestamp of when the domain was last updated."""
