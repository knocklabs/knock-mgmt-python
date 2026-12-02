# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["GuideGroupDisplaySequenceParam"]


class GuideGroupDisplaySequenceParam(TypedDict, total=False):
    """The order the group's guides are shown in, as lists of guide keys.

    Unthrottled guides come first.
    """

    throttled: Required[SequenceNotStr[str]]
    """
    The keys of the guides that wait for the group's display interval, in display
    order.
    """

    unthrottled: Required[SequenceNotStr[str]]
    """
    The keys of the guides that skip the group's display interval, in display order.
    """
