# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .commit import Commit
from .._models import BaseModel

__all__ = ["CommitRevertResponse"]


class CommitRevertResponse(BaseModel):
    """The response from reverting a commit, with the new commit under `commit`."""

    commit: Commit
    """A commit is a change to a resource within an environment, made by an author."""
