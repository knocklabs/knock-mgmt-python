# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel
from .guide_group import GuideGroup
from .shared.page_info import PageInfo

__all__ = ["GuideGroupListResponse"]


class GuideGroupListResponse(BaseModel):
    """A paginated list of GuideGroup.

    Contains a list of entries and page information.
    """

    entries: List[GuideGroup]
    """A list of entries."""

    page_info: PageInfo
    """The information about a paginated result."""
