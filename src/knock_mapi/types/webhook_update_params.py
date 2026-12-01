# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .webhook_request_param import WebhookRequestParam

__all__ = ["WebhookUpdateParams"]


class WebhookUpdateParams(TypedDict, total=False):
    webhook: Required[WebhookRequestParam]
    """The request body for creating or updating an outbound webhook."""

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""
