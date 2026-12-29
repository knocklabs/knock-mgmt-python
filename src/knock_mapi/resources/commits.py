# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import commit_list_params, commit_revert_params, commit_commit_all_params, commit_promote_all_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncEntriesCursor, AsyncEntriesCursor
from .._base_client import AsyncPaginator, make_request_options
from ..types.commit import Commit
from ..types.commit_revert_response import CommitRevertResponse
from ..types.commit_commit_all_response import CommitCommitAllResponse
from ..types.commit_promote_all_response import CommitPromoteAllResponse
from ..types.commit_promote_one_response import CommitPromoteOneResponse

__all__ = ["CommitsResource", "AsyncCommitsResource"]


class CommitsResource(SyncAPIResource):
    """Commits are versioned changes to resources."""

    @cached_property
    def with_raw_response(self) -> CommitsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return CommitsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CommitsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return CommitsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Commit:
        """
        Retrieve a single commit by its ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/v1/commits/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Commit,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        limit: int | Omit = omit,
        promote_group_id: str | Omit = omit,
        promoted: bool | Omit = omit,
        promoted_from_environment: str | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: Union[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ],
            List[
                Literal[
                    "audience",
                    "email_layout",
                    "guide",
                    "message_type",
                    "partial",
                    "reusable_request",
                    "translation",
                    "workflow",
                ]
            ],
        ]
        | Omit = omit,
        since: Union[str, datetime] | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[Commit]:
        """Returns a paginated list of commits in a given environment.

        The commits are
        ordered from most recent first.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          limit: The number of entries to fetch per-page.

          promote_group_id: Filter commits to those created by a single promote. Every commit copied into an
              environment by the same promote shares one `promote_group_id`.

          promoted: Whether to show commits in the given environment that have not been promoted to
              the subsequent environment (false) or commits which have been promoted (true).

          promoted_from_environment: Filter promoted commits by the slug of the environment or branch they were
              promoted from.

          resource_id: Filter commits by resource identifier. Must be used together with resource_type.
              For most resources, this will be the resource key. In the case of translations,
              this will be the locale code and namespace, separated by a `/`. For example,
              `en/courses` or `en`.

          resource_type: Filter commits by resource type(s). Accepts a single type or array of types. Can
              be combined with resource_id to filter for specific resources.

          since: Only return commits that landed in the environment at or after this RFC 3339
              timestamp. A promoted commit lands at its `promoted_at`, even though its
              `created_at` is when it was first made. Useful for catching up after missed
              webhooks.

          until: Only return commits that landed in the environment at or before this RFC 3339
              timestamp. A promoted commit lands at its `promoted_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/commits",
            page=SyncEntriesCursor[Commit],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "branch": branch,
                        "environment": environment,
                        "limit": limit,
                        "promote_group_id": promote_group_id,
                        "promoted": promoted,
                        "promoted_from_environment": promoted_from_environment,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                        "since": since,
                        "until": until,
                    },
                    commit_list_params.CommitListParams,
                ),
            ),
            model=Commit,
        )

    def commit_all(
        self,
        *,
        allow_empty: bool | Omit = omit,
        branch: str | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: Union[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ],
            List[
                Literal[
                    "audience",
                    "email_layout",
                    "guide",
                    "message_type",
                    "partial",
                    "reusable_request",
                    "translation",
                    "workflow",
                ]
            ],
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitCommitAllResponse:
        """Commit all changes across all resources in the given environment.

        When writes
        are limited to development, this endpoint accepts the development environment.

        Args:
          allow_empty: When used with a single resource_type and resource_id, creates a new version
              with identical content and commits it if there are no unpublished changes.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          commit_message: An optional message to include in a commit.

          environment: The environment slug. When omitted, the account's default environment is used.

          resource_id: Filter changes to commit by resource identifier. Must be used together with
              resource_type.

          resource_type: Filter changes to commit by resource type(s). Accepts a single type or array of
              types. Can be combined with resource_id to filter for specific resources.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/v1/commits",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "allow_empty": allow_empty,
                        "branch": branch,
                        "commit_message": commit_message,
                        "environment": environment,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                    },
                    commit_commit_all_params.CommitCommitAllParams,
                ),
            ),
            cast_to=CommitCommitAllResponse,
        )

    def promote_all(
        self,
        *,
        to_environment: str,
        branch: str | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: Union[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ],
            List[
                Literal[
                    "audience",
                    "email_layout",
                    "guide",
                    "message_type",
                    "partial",
                    "reusable_request",
                    "translation",
                    "workflow",
                ]
            ],
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitPromoteAllResponse:
        """
        Promote all changes across all resources to the target environment from its
        preceding environment.

        Args:
          to_environment: A slug of the target environment to which you want to promote all changes from
              its directly preceding environment.

              For example, if you have three environments “development”, “staging”, and
              “production” (in that order), setting this param to “production” will promote
              all commits not currently in production from staging.

              When this param is set to `"development"`, the `"branch"` param must be
              provided.

          branch: The slug of the branch to promote all changes from.

          resource_id: Filter commits to promote by resource identifier. Must be used together with
              resource_type.

          resource_type: Filter commits to promote by resource type(s). Accepts a single type or array of
              types. Can be combined with resource_id to filter for specific resources.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            "/v1/commits/promote",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "to_environment": to_environment,
                        "branch": branch,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                    },
                    commit_promote_all_params.CommitPromoteAllParams,
                ),
            ),
            cast_to=CommitPromoteAllResponse,
        )

    def promote_one(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitPromoteOneResponse:
        """
        Promotes one change to the subsequent environment.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template("/v1/commits/{id}/promote", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommitPromoteOneResponse,
        )

    def revert(
        self,
        id: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitRevertResponse:
        """Reverts a commit in the given environment.

        Creates and commits a new version of
        the resource that matches its version before the commit, and returns that new
        commit. Uncommitted changes to the resource are discarded.

        When all environments are writeable, resources can only be reverted in their
        origin environment or a branch of it.

        Otherwise, resources can only be reverted in development or branches.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template("/v1/commits/{id}/revert", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "branch": branch,
                        "environment": environment,
                    },
                    commit_revert_params.CommitRevertParams,
                ),
            ),
            cast_to=CommitRevertResponse,
        )


class AsyncCommitsResource(AsyncAPIResource):
    """Commits are versioned changes to resources."""

    @cached_property
    def with_raw_response(self) -> AsyncCommitsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCommitsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCommitsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncCommitsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Commit:
        """
        Retrieve a single commit by its ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/v1/commits/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Commit,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        limit: int | Omit = omit,
        promote_group_id: str | Omit = omit,
        promoted: bool | Omit = omit,
        promoted_from_environment: str | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: Union[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ],
            List[
                Literal[
                    "audience",
                    "email_layout",
                    "guide",
                    "message_type",
                    "partial",
                    "reusable_request",
                    "translation",
                    "workflow",
                ]
            ],
        ]
        | Omit = omit,
        since: Union[str, datetime] | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Commit, AsyncEntriesCursor[Commit]]:
        """Returns a paginated list of commits in a given environment.

        The commits are
        ordered from most recent first.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          limit: The number of entries to fetch per-page.

          promote_group_id: Filter commits to those created by a single promote. Every commit copied into an
              environment by the same promote shares one `promote_group_id`.

          promoted: Whether to show commits in the given environment that have not been promoted to
              the subsequent environment (false) or commits which have been promoted (true).

          promoted_from_environment: Filter promoted commits by the slug of the environment or branch they were
              promoted from.

          resource_id: Filter commits by resource identifier. Must be used together with resource_type.
              For most resources, this will be the resource key. In the case of translations,
              this will be the locale code and namespace, separated by a `/`. For example,
              `en/courses` or `en`.

          resource_type: Filter commits by resource type(s). Accepts a single type or array of types. Can
              be combined with resource_id to filter for specific resources.

          since: Only return commits that landed in the environment at or after this RFC 3339
              timestamp. A promoted commit lands at its `promoted_at`, even though its
              `created_at` is when it was first made. Useful for catching up after missed
              webhooks.

          until: Only return commits that landed in the environment at or before this RFC 3339
              timestamp. A promoted commit lands at its `promoted_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/commits",
            page=AsyncEntriesCursor[Commit],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "branch": branch,
                        "environment": environment,
                        "limit": limit,
                        "promote_group_id": promote_group_id,
                        "promoted": promoted,
                        "promoted_from_environment": promoted_from_environment,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                        "since": since,
                        "until": until,
                    },
                    commit_list_params.CommitListParams,
                ),
            ),
            model=Commit,
        )

    async def commit_all(
        self,
        *,
        allow_empty: bool | Omit = omit,
        branch: str | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: Union[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ],
            List[
                Literal[
                    "audience",
                    "email_layout",
                    "guide",
                    "message_type",
                    "partial",
                    "reusable_request",
                    "translation",
                    "workflow",
                ]
            ],
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitCommitAllResponse:
        """Commit all changes across all resources in the given environment.

        When writes
        are limited to development, this endpoint accepts the development environment.

        Args:
          allow_empty: When used with a single resource_type and resource_id, creates a new version
              with identical content and commits it if there are no unpublished changes.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          commit_message: An optional message to include in a commit.

          environment: The environment slug. When omitted, the account's default environment is used.

          resource_id: Filter changes to commit by resource identifier. Must be used together with
              resource_type.

          resource_type: Filter changes to commit by resource type(s). Accepts a single type or array of
              types. Can be combined with resource_id to filter for specific resources.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/v1/commits",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "allow_empty": allow_empty,
                        "branch": branch,
                        "commit_message": commit_message,
                        "environment": environment,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                    },
                    commit_commit_all_params.CommitCommitAllParams,
                ),
            ),
            cast_to=CommitCommitAllResponse,
        )

    async def promote_all(
        self,
        *,
        to_environment: str,
        branch: str | Omit = omit,
        resource_id: str | Omit = omit,
        resource_type: Union[
            Literal[
                "audience",
                "email_layout",
                "guide",
                "message_type",
                "partial",
                "reusable_request",
                "translation",
                "workflow",
            ],
            List[
                Literal[
                    "audience",
                    "email_layout",
                    "guide",
                    "message_type",
                    "partial",
                    "reusable_request",
                    "translation",
                    "workflow",
                ]
            ],
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitPromoteAllResponse:
        """
        Promote all changes across all resources to the target environment from its
        preceding environment.

        Args:
          to_environment: A slug of the target environment to which you want to promote all changes from
              its directly preceding environment.

              For example, if you have three environments “development”, “staging”, and
              “production” (in that order), setting this param to “production” will promote
              all commits not currently in production from staging.

              When this param is set to `"development"`, the `"branch"` param must be
              provided.

          branch: The slug of the branch to promote all changes from.

          resource_id: Filter commits to promote by resource identifier. Must be used together with
              resource_type.

          resource_type: Filter commits to promote by resource type(s). Accepts a single type or array of
              types. Can be combined with resource_id to filter for specific resources.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            "/v1/commits/promote",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "to_environment": to_environment,
                        "branch": branch,
                        "resource_id": resource_id,
                        "resource_type": resource_type,
                    },
                    commit_promote_all_params.CommitPromoteAllParams,
                ),
            ),
            cast_to=CommitPromoteAllResponse,
        )

    async def promote_one(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitPromoteOneResponse:
        """
        Promotes one change to the subsequent environment.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template("/v1/commits/{id}/promote", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CommitPromoteOneResponse,
        )

    async def revert(
        self,
        id: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CommitRevertResponse:
        """Reverts a commit in the given environment.

        Creates and commits a new version of
        the resource that matches its version before the commit, and returns that new
        commit. Uncommitted changes to the resource are discarded.

        When all environments are writeable, resources can only be reverted in their
        origin environment or a branch of it.

        Otherwise, resources can only be reverted in development or branches.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template("/v1/commits/{id}/revert", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "branch": branch,
                        "environment": environment,
                    },
                    commit_revert_params.CommitRevertParams,
                ),
            ),
            cast_to=CommitRevertResponse,
        )


class CommitsResourceWithRawResponse:
    def __init__(self, commits: CommitsResource) -> None:
        self._commits = commits

        self.retrieve = to_raw_response_wrapper(
            commits.retrieve,
        )
        self.list = to_raw_response_wrapper(
            commits.list,
        )
        self.commit_all = to_raw_response_wrapper(
            commits.commit_all,
        )
        self.promote_all = to_raw_response_wrapper(
            commits.promote_all,
        )
        self.promote_one = to_raw_response_wrapper(
            commits.promote_one,
        )
        self.revert = to_raw_response_wrapper(
            commits.revert,
        )


class AsyncCommitsResourceWithRawResponse:
    def __init__(self, commits: AsyncCommitsResource) -> None:
        self._commits = commits

        self.retrieve = async_to_raw_response_wrapper(
            commits.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            commits.list,
        )
        self.commit_all = async_to_raw_response_wrapper(
            commits.commit_all,
        )
        self.promote_all = async_to_raw_response_wrapper(
            commits.promote_all,
        )
        self.promote_one = async_to_raw_response_wrapper(
            commits.promote_one,
        )
        self.revert = async_to_raw_response_wrapper(
            commits.revert,
        )


class CommitsResourceWithStreamingResponse:
    def __init__(self, commits: CommitsResource) -> None:
        self._commits = commits

        self.retrieve = to_streamed_response_wrapper(
            commits.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            commits.list,
        )
        self.commit_all = to_streamed_response_wrapper(
            commits.commit_all,
        )
        self.promote_all = to_streamed_response_wrapper(
            commits.promote_all,
        )
        self.promote_one = to_streamed_response_wrapper(
            commits.promote_one,
        )
        self.revert = to_streamed_response_wrapper(
            commits.revert,
        )


class AsyncCommitsResourceWithStreamingResponse:
    def __init__(self, commits: AsyncCommitsResource) -> None:
        self._commits = commits

        self.retrieve = async_to_streamed_response_wrapper(
            commits.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            commits.list,
        )
        self.commit_all = async_to_streamed_response_wrapper(
            commits.commit_all,
        )
        self.promote_all = async_to_streamed_response_wrapper(
            commits.promote_all,
        )
        self.promote_one = async_to_streamed_response_wrapper(
            commits.promote_one,
        )
        self.revert = async_to_streamed_response_wrapper(
            commits.revert,
        )
