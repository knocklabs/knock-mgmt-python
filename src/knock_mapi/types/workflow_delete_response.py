# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .._models import BaseModel

__all__ = ["WorkflowDeleteResponse"]


class WorkflowDeleteResponse(BaseModel):
    """The response from archiving a workflow."""

    result: str
    """The result of the archive operation."""

    workflow: "Workflow"
    """A workflow object.

    Read more in the [docs](https://docs.knock.app/concepts/workflows).
    """


from .workflow import Workflow
