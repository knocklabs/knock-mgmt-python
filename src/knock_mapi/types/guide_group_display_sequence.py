# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel

__all__ = ["GuideGroupDisplaySequence"]


class GuideGroupDisplaySequence(BaseModel):
    """The order the group's guides are shown in, as lists of guide keys.

    Unthrottled guides come first.
    """

    throttled: List[str]
    """
    The keys of the guides that wait for the group's display interval, in display
    order.
    """

    unthrottled: List[str]
    """
    The keys of the guides that skip the group's display interval, in display order.
    """
