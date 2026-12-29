# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["CommitListParams"]


class CommitListParams(TypedDict, total=False):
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

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    limit: int
    """The number of entries to fetch per-page."""

    promote_group_id: str
    """Filter commits to those created by a single promote.

    Every commit copied into an environment by the same promote shares one
    `promote_group_id`.
    """

    promoted: bool
    """
    Whether to show commits in the given environment that have not been promoted to
    the subsequent environment (false) or commits which have been promoted (true).
    """

    promoted_from_environment: str
    """
    Filter promoted commits by the slug of the environment or branch they were
    promoted from.
    """

    resource_id: str
    """Filter commits by resource identifier.

    Must be used together with resource_type. For most resources, this will be the
    resource key. In the case of translations, this will be the locale code and
    namespace, separated by a `/`. For example, `en/courses` or `en`.
    """

    resource_type: Union[
        Literal[
            "audience",
            "email_layout",
            "guide",
            "message_type",
            "partial",
            "reusable_request",
            "translation",
            "workflow",
        ],
        List[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ]
        ],
    ]
    """Filter commits by resource type(s).

    Accepts a single type or array of types. Can be combined with resource_id to
    filter for specific resources.
    """

    since: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Only return commits that landed in the environment at or after this RFC 3339
    timestamp. A promoted commit lands at its `promoted_at`, even though its
    `created_at` is when it was first made. Useful for catching up after missed
    webhooks.
    """

    until: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """
    Only return commits that landed in the environment at or before this RFC 3339
    timestamp. A promoted commit lands at its `promoted_at`.
    """
