# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = ["DomainUpdateParams", "Domain", "DomainPreferenceCenterDomainRequest", "DomainTrackingLinkDomainRequest"]


class DomainUpdateParams(TypedDict, total=False):
    domain: Required[Domain]
    """A request to create or update a domain.

    The fields it takes depend on `type`, which is optional on updates, so an update
    can match more than one schema.
    """


class DomainPreferenceCenterDomainRequest(TypedDict, total=False):
    """A request to create or update a preference center domain."""

    environments: Optional[SequenceNotStr[str]]
    """
    The slugs of the environments in this project to activate the domain in,
    replacing the current ones. Omit to leave them unchanged. Only a verified domain
    can change environments. Activating a domain in an environment moves it from the
    domain that had it.
    """

    type: Literal["preference_center"]
    """Required when creating the domain. Can't be changed afterwards."""


class DomainTrackingLinkDomainRequest(TypedDict, total=False):
    """A request to create or update a tracking link domain."""

    environments: Optional[SequenceNotStr[str]]
    """
    The slugs of the environments in this project to use the domain in, replacing
    the current ones. Omit to leave them unchanged. Only a verified domain can
    change environments. Only one is used when verified domains overlap, so avoid
    assigning the same link type and environment to more than one.
    """

    link_types: Optional[List[Literal["longlink", "shortlink", "tracking_pixel"]]]
    """The kinds of tracking the domain serves, replacing the current ones.

    Omit to leave them unchanged. Can be set on create, then changed only once the
    domain is verified. Only one is used when verified domains overlap, so avoid
    assigning the same link type and environment to more than one.
    """

    type: Literal["tracking_link"]
    """Required when creating the domain. Can't be changed afterwards."""


Domain: TypeAlias = Union[DomainPreferenceCenterDomainRequest, DomainTrackingLinkDomainRequest]
