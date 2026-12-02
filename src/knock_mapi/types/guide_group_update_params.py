# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .guide_group_display_interval_param import GuideGroupDisplayIntervalParam
from .guide_group_display_sequence_param import GuideGroupDisplaySequenceParam

__all__ = ["GuideGroupUpdateParams", "GuideGroup"]


class GuideGroupUpdateParams(TypedDict, total=False):
    guide_group: Required[GuideGroup]
    """The guide group fields to change.

    Every field is optional, and a field left out stays as it is.
    """

    branch: str
    """The slug of a branch to use.

    When `environment` is omitted, the branch is resolved from Development after the
    account default is injected. When `environment` is supplied, it must be
    `"development"`.
    """

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""


class GuideGroup(TypedDict, total=False):
    """The guide group fields to change.

    Every field is optional, and a field left out stays as it is.
    """

    display_interval: Optional[GuideGroupDisplayIntervalParam]
    """
    How long to wait after one throttled guide is shown before showing the next, as
    a unit and a value.
    """

    display_sequence: GuideGroupDisplaySequenceParam
    """The order the group's guides are shown in, as lists of guide keys.

    Unthrottled guides come first.
    """

    preview_url: Optional[str]
    """An http or https URL that guide previews open, unless a guide sets its own.

    Pass null to clear it.
    """
