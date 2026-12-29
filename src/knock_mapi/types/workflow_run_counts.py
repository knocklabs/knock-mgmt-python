# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

__all__ = ["WorkflowRunCounts"]


class WorkflowRunCounts(BaseModel):
    """The number of workflow runs triggered, and of runs that ended with each outcome.

    A run that is still in progress has no outcome yet.
    """

    cancelled: int
    """Runs that were cancelled, or triggered while the workflow was inactive."""

    completed: int
    """Runs that completed."""

    errored: int
    """Runs that ended with an error."""

    exited: int
    """Runs that exited early on the workflow's exit conditions."""

    triggered: int
    """Runs triggered."""
