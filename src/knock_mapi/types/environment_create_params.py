# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["EnvironmentCreateParams"]


class EnvironmentCreateParams(TypedDict, total=False):
    name: Required[str]
    """A human-readable name for the environment.

    The environment's slug is derived from it and must be unique in the project.
    """

    hide_pii_data: bool
    """Whether to hide PII data in the dashboard for the environment.

    Read more in the
    [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).
    """

    label_color: Optional[str]
    """A 3- or 6-digit hex color code for the environment label in the dashboard.

    A color is picked at random when omitted.
    """

    preceding_environment: Optional[str]
    """The slug of the environment the new environment comes directly after.

    Cannot be the last environment (Production). Defaults to the environment just
    before Production.
    """
