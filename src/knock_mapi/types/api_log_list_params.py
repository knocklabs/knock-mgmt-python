# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["APILogListParams"]


class APILogListParams(TypedDict, total=False):
    after: str
    """The cursor to fetch entries after."""

    before: str
    """The cursor to fetch entries before."""

    branch: str
    """The slug of a branch to use.

    When `environment` is omitted, the branch is resolved from Development after the
    account default is injected. When `environment` is supplied, it must be
    `"development"`.
    """

    ending_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only return requests logged before this RFC 3339 timestamp."""

    endpoint_type: Union[
        Literal[
            "audiences",
            "bulk_operations",
            "feeds",
            "integrations",
            "messages",
            "objects",
            "preferences",
            "providers",
            "schedules",
            "tenants",
            "users",
            "workflows",
        ],
        List[
            Literal[
                "audiences",
                "bulk_operations",
                "feeds",
                "integrations",
                "messages",
                "objects",
                "preferences",
                "providers",
                "schedules",
                "tenants",
                "users",
                "workflows",
            ]
        ],
    ]
    """
    Only return requests to these groups of endpoints, named by the first segment of
    the path after `/v1`. Accepts one value or an array.
    """

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    limit: int
    """The number of entries to fetch per page, at most 50. Defaults to 50."""

    path: Union[str, SequenceNotStr[str]]
    """
    Only return requests to these exact paths, such as
    `/v1/workflows/new-comment/trigger`. Only workflow endpoint paths can be
    filtered on, so `endpoint_type` must be omitted or `workflows`. Accepts one
    value or an array.
    """

    starting_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Only return requests logged at or after this RFC 3339 timestamp."""

    status: Literal["succeeded", "failed"]
    """
    Only return requests that succeeded (status code below 400) or failed (400 or
    above).
    """
