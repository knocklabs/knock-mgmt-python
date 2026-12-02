# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel
from .guide_group import GuideGroup

__all__ = ["GuideGroupUpdateResponse"]


class GuideGroupUpdateResponse(BaseModel):
    """Wraps the GuideGroup response under the `guide_group` key."""

    guide_group: GuideGroup
    """
    A guide group sets the order guides are shown in and how long to wait between
    them. Each environment has one group, with the key `default`, that holds every
    guide in the environment.
    """
