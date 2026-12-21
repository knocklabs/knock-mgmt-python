# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["TranslationDeleteParams"]


class TranslationDeleteParams(TypedDict, total=False):
    environment: str
    """The environment slug. When omitted, the account's default environment is used."""

    namespace: str
    """The namespace of the translation. Omit it for a translation without one."""

    tenant: str
    """The tenant of the translation. Omit it for a translation without one."""
