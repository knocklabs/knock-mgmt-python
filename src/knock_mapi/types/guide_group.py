# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel
from .guide_group_display_interval import GuideGroupDisplayInterval
from .guide_group_display_sequence import GuideGroupDisplaySequence

__all__ = ["GuideGroup"]


class GuideGroup(BaseModel):
    """
    A guide group sets the order guides are shown in and how long to wait between them. Each environment has one group, with the key `default`, that holds every guide in the environment.
    """

    created_at: datetime
    """The timestamp of when the guide group was created."""

    display_interval: Optional[GuideGroupDisplayInterval] = None
    """
    How long to wait after one throttled guide is shown before showing the next, as
    a unit and a value.
    """

    display_sequence: GuideGroupDisplaySequence
    """The order the group's guides are shown in, as lists of guide keys.

    Unthrottled guides come first.
    """

    key: str
    """The key of the guide group. Always `default`."""

    name: str
    """The name of the guide group."""

    preview_url: Optional[str] = None
    """The URL that guide previews open, unless a guide sets its own."""

    updated_at: datetime
    """The timestamp of when the guide group was last updated."""
