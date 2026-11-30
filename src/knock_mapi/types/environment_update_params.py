# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["EnvironmentUpdateParams"]


class EnvironmentUpdateParams(TypedDict, total=False):
    hide_pii_data: bool
    """Whether to hide PII data in the dashboard for the environment.

    Read more in the
    [data obfuscation docs](https://docs.knock.app/manage-your-account/data-obfuscation).
    """

    label_color: str
    """A 3- or 6-digit hex color code for the environment label in the dashboard."""

    name: str
    """A new name for the environment.

    Renaming an environment you created also changes its slug. Production keeps its
    slug. Other Knock-defined environments can't be renamed, and a name other than
    their current one returns an error.
    """
