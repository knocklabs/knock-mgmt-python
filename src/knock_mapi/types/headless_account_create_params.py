# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["HeadlessAccountCreateParams", "ProofOfWork"]


class HeadlessAccountCreateParams(TypedDict, total=False):
    proof_of_work: ProofOfWork
    """A challenge from the challenge endpoint and the nonce that solves it."""


class ProofOfWork(TypedDict, total=False):
    """A challenge from the challenge endpoint and the nonce that solves it."""

    challenge: Required[str]
    """The challenge, as issued."""

    nonce: Required[str]
    """The nonce that solves the challenge, at most 64 bytes."""
