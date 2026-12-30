# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..types import (
    message_type_list_params,
    message_type_delete_params,
    message_type_upsert_params,
    message_type_discard_params,
    message_type_retrieve_params,
    message_type_validate_params,
    message_type_unarchive_params,
)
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
from ..types.message_type import MessageType
from ..types.message_type_request_param import MessageTypeRequestParam
from ..types.message_type_delete_response import MessageTypeDeleteResponse
from ..types.message_type_upsert_response import MessageTypeUpsertResponse
from ..types.message_type_discard_response import MessageTypeDiscardResponse
from ..types.message_type_validate_response import MessageTypeValidateResponse
from ..types.message_type_unarchive_response import MessageTypeUnarchiveResponse

__all__ = ["MessageTypesResource", "AsyncMessageTypesResource"]


class MessageTypesResource(SyncAPIResource):
    """
    A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
    """

    @cached_property
    def with_raw_response(self) -> MessageTypesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return MessageTypesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MessageTypesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return MessageTypesResourceWithStreamingResponse(self)

    def retrieve(
        self,
        message_type_key: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageType:
        """Retrieve a message type by its key.

        When the environment is omitted, the account
        default is used. Root environments share the Development catalog.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return self._get(
            path_template("/v1/message_types/{message_type_key}", message_type_key=message_type_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "annotate": annotate,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                    },
                    message_type_retrieve_params.MessageTypeRetrieveParams,
                ),
            ),
            cast_to=MessageType,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        annotate: bool | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[MessageType]:
        """Returns a paginated list of message types.

        When the environment is omitted, the
        account default is used. Root environments share the Development catalog.

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/message_types",
            page=SyncEntriesCursor[MessageType],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "annotate": annotate,
                        "before": before,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "limit": limit,
                    },
                    message_type_list_params.MessageTypeListParams,
                ),
            ),
            model=MessageType,
        )

    def delete(
        self,
        message_type_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeDeleteResponse:
        """
        Archives a message type by key across all environments and branches, not only
        the one in the request. The token needs the `message_types:manage` permission in
        every environment that holds a copy of the message type.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development, so archiving from any root
        environment archives that same message type. Archiving renames the message
        type's key, so a new message type can use the key.

        Returns a 422 with the code `message_type_in_use` while a guide in any
        environment uses the message type, in its current or committed version. Remove
        it from those guides first. Returns a 404 when no live message type has the key,
        including when it's already archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return self._delete(
            path_template("/v1/message_types/{message_type_key}", message_type_key=message_type_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, message_type_delete_params.MessageTypeDeleteParams),
            ),
            cast_to=MessageTypeDeleteResponse,
        )

    def discard(
        self,
        message_type_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeDiscardResponse:
        """
        Discards the uncommitted changes to a message type, returning it to its last
        committed version. Only the copy the request reads is changed: the branch's copy
        when a branch is given, otherwise the shared Development catalog.

        When the environment is omitted, the account default is used. Returns the
        message type unchanged when it has no uncommitted changes. Returns a 422 when
        the message type has never been committed, or can't be changed in the
        environment.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return self._put(
            path_template("/v1/message_types/{message_type_key}/discard", message_type_key=message_type_key),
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
                    message_type_discard_params.MessageTypeDiscardParams,
                ),
            ),
            cast_to=MessageTypeDiscardResponse,
        )

    def unarchive(
        self,
        message_type_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeUnarchiveResponse:
        """
        Restores an archived message type by its original key, with every copy archived
        alongside it in other environments and branches. The token needs the
        `message_types:manage` permission in every environment that holds a copy of the
        archived message type.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development, so unarchiving from any root
        environment restores that same message type. When the key was archived more than
        once, the most recent archive is restored.

        Returns a 404 when the key isn't archived, including when an earlier or
        concurrent request already restored it. Returns a 422 with the code `key_in_use`
        when a live message type uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return self._put(
            path_template("/v1/message_types/{message_type_key}/unarchive", message_type_key=message_type_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"environment": environment}, message_type_unarchive_params.MessageTypeUnarchiveParams
                ),
            ),
            cast_to=MessageTypeUnarchiveResponse,
        )

    def upsert(
        self,
        message_type_key: str,
        *,
        message_type: MessageTypeRequestParam,
        allow_empty: bool | Omit = omit,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        commit: bool | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        force: bool | Omit = omit,
        preserve_semver: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeUpsertResponse:
        """
        Updates a message type, or creates a new one if it does not yet exist.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development. Requests against other root
        environments read and write that same catalog.

        Args:
          message_type: A request to create a message type.

          allow_empty: When used with commit, creates a new version with identical content and commits
              it if there are no unpublished changes.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          commit: Whether to commit the resource at the same time as modifying it.

          commit_message: The message to commit the resource with, only used if `commit` is `true`.

          environment: The environment slug. When omitted, the account's default environment is used.

          force: When set to true, forces the upsert to override existing content regardless of
              environment restrictions. This bypasses the development-only environment check
              and origin environment checks.

          preserve_semver: When set to true with `commit`, publishes the message type at the `semver` given
              in the request body instead of the next computed semver. The semver must not be
              lower than the last published one, and can only equal it when the variants are
              unchanged. Useful for keeping message types in step across accounts. Not
              supported on branches.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return self._put(
            path_template("/v1/message_types/{message_type_key}", message_type_key=message_type_key),
            body=maybe_transform({"message_type": message_type}, message_type_upsert_params.MessageTypeUpsertParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "allow_empty": allow_empty,
                        "annotate": annotate,
                        "branch": branch,
                        "commit": commit,
                        "commit_message": commit_message,
                        "environment": environment,
                        "force": force,
                        "preserve_semver": preserve_semver,
                    },
                    message_type_upsert_params.MessageTypeUpsertParams,
                ),
            ),
            cast_to=MessageTypeUpsertResponse,
        )

    def validate(
        self,
        message_type_key: str,
        *,
        message_type: MessageTypeRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeValidateResponse:
        """
        Validates a message type payload without persisting it.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development.

        Args:
          message_type: A request to create a message type.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return self._put(
            path_template("/v1/message_types/{message_type_key}/validate", message_type_key=message_type_key),
            body=maybe_transform(
                {"message_type": message_type}, message_type_validate_params.MessageTypeValidateParams
            ),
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
                    message_type_validate_params.MessageTypeValidateParams,
                ),
            ),
            cast_to=MessageTypeValidateResponse,
        )


class AsyncMessageTypesResource(AsyncAPIResource):
    """
    A message type allows you to specify an in-app schema that defines the fields available for your in-app notifications.
    """

    @cached_property
    def with_raw_response(self) -> AsyncMessageTypesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMessageTypesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMessageTypesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncMessageTypesResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        message_type_key: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageType:
        """Retrieve a message type by its key.

        When the environment is omitted, the account
        default is used. Root environments share the Development catalog.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return await self._get(
            path_template("/v1/message_types/{message_type_key}", message_type_key=message_type_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "annotate": annotate,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                    },
                    message_type_retrieve_params.MessageTypeRetrieveParams,
                ),
            ),
            cast_to=MessageType,
        )

    def list(
        self,
        *,
        after: str | Omit = omit,
        annotate: bool | Omit = omit,
        before: str | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[MessageType, AsyncEntriesCursor[MessageType]]:
        """Returns a paginated list of message types.

        When the environment is omitted, the
        account default is used. Root environments share the Development catalog.

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/message_types",
            page=AsyncEntriesCursor[MessageType],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "annotate": annotate,
                        "before": before,
                        "branch": branch,
                        "environment": environment,
                        "hide_uncommitted_changes": hide_uncommitted_changes,
                        "limit": limit,
                    },
                    message_type_list_params.MessageTypeListParams,
                ),
            ),
            model=MessageType,
        )

    async def delete(
        self,
        message_type_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeDeleteResponse:
        """
        Archives a message type by key across all environments and branches, not only
        the one in the request. The token needs the `message_types:manage` permission in
        every environment that holds a copy of the message type.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development, so archiving from any root
        environment archives that same message type. Archiving renames the message
        type's key, so a new message type can use the key.

        Returns a 422 with the code `message_type_in_use` while a guide in any
        environment uses the message type, in its current or committed version. Remove
        it from those guides first. Returns a 404 when no live message type has the key,
        including when it's already archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return await self._delete(
            path_template("/v1/message_types/{message_type_key}", message_type_key=message_type_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, message_type_delete_params.MessageTypeDeleteParams
                ),
            ),
            cast_to=MessageTypeDeleteResponse,
        )

    async def discard(
        self,
        message_type_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeDiscardResponse:
        """
        Discards the uncommitted changes to a message type, returning it to its last
        committed version. Only the copy the request reads is changed: the branch's copy
        when a branch is given, otherwise the shared Development catalog.

        When the environment is omitted, the account default is used. Returns the
        message type unchanged when it has no uncommitted changes. Returns a 422 when
        the message type has never been committed, or can't be changed in the
        environment.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return await self._put(
            path_template("/v1/message_types/{message_type_key}/discard", message_type_key=message_type_key),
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
                    message_type_discard_params.MessageTypeDiscardParams,
                ),
            ),
            cast_to=MessageTypeDiscardResponse,
        )

    async def unarchive(
        self,
        message_type_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeUnarchiveResponse:
        """
        Restores an archived message type by its original key, with every copy archived
        alongside it in other environments and branches. The token needs the
        `message_types:manage` permission in every environment that holds a copy of the
        archived message type.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development, so unarchiving from any root
        environment restores that same message type. When the key was archived more than
        once, the most recent archive is restored.

        Returns a 404 when the key isn't archived, including when an earlier or
        concurrent request already restored it. Returns a 422 with the code `key_in_use`
        when a live message type uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return await self._put(
            path_template("/v1/message_types/{message_type_key}/unarchive", message_type_key=message_type_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, message_type_unarchive_params.MessageTypeUnarchiveParams
                ),
            ),
            cast_to=MessageTypeUnarchiveResponse,
        )

    async def upsert(
        self,
        message_type_key: str,
        *,
        message_type: MessageTypeRequestParam,
        allow_empty: bool | Omit = omit,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        commit: bool | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        force: bool | Omit = omit,
        preserve_semver: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeUpsertResponse:
        """
        Updates a message type, or creates a new one if it does not yet exist.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development. Requests against other root
        environments read and write that same catalog.

        Args:
          message_type: A request to create a message type.

          allow_empty: When used with commit, creates a new version with identical content and commits
              it if there are no unpublished changes.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          commit: Whether to commit the resource at the same time as modifying it.

          commit_message: The message to commit the resource with, only used if `commit` is `true`.

          environment: The environment slug. When omitted, the account's default environment is used.

          force: When set to true, forces the upsert to override existing content regardless of
              environment restrictions. This bypasses the development-only environment check
              and origin environment checks.

          preserve_semver: When set to true with `commit`, publishes the message type at the `semver` given
              in the request body instead of the next computed semver. The semver must not be
              lower than the last published one, and can only equal it when the variants are
              unchanged. Useful for keeping message types in step across accounts. Not
              supported on branches.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return await self._put(
            path_template("/v1/message_types/{message_type_key}", message_type_key=message_type_key),
            body=await async_maybe_transform(
                {"message_type": message_type}, message_type_upsert_params.MessageTypeUpsertParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "allow_empty": allow_empty,
                        "annotate": annotate,
                        "branch": branch,
                        "commit": commit,
                        "commit_message": commit_message,
                        "environment": environment,
                        "force": force,
                        "preserve_semver": preserve_semver,
                    },
                    message_type_upsert_params.MessageTypeUpsertParams,
                ),
            ),
            cast_to=MessageTypeUpsertResponse,
        )

    async def validate(
        self,
        message_type_key: str,
        *,
        message_type: MessageTypeRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageTypeValidateResponse:
        """
        Validates a message type payload without persisting it.

        When the environment is omitted, the account default is used. Message types are
        an account-shared catalog stored in Development.

        Args:
          message_type: A request to create a message type.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from the account's default environment.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not message_type_key:
            raise ValueError(f"Expected a non-empty value for `message_type_key` but received {message_type_key!r}")
        return await self._put(
            path_template("/v1/message_types/{message_type_key}/validate", message_type_key=message_type_key),
            body=await async_maybe_transform(
                {"message_type": message_type}, message_type_validate_params.MessageTypeValidateParams
            ),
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
                    message_type_validate_params.MessageTypeValidateParams,
                ),
            ),
            cast_to=MessageTypeValidateResponse,
        )


class MessageTypesResourceWithRawResponse:
    def __init__(self, message_types: MessageTypesResource) -> None:
        self._message_types = message_types

        self.retrieve = to_raw_response_wrapper(
            message_types.retrieve,
        )
        self.list = to_raw_response_wrapper(
            message_types.list,
        )
        self.delete = to_raw_response_wrapper(
            message_types.delete,
        )
        self.discard = to_raw_response_wrapper(
            message_types.discard,
        )
        self.unarchive = to_raw_response_wrapper(
            message_types.unarchive,
        )
        self.upsert = to_raw_response_wrapper(
            message_types.upsert,
        )
        self.validate = to_raw_response_wrapper(
            message_types.validate,
        )


class AsyncMessageTypesResourceWithRawResponse:
    def __init__(self, message_types: AsyncMessageTypesResource) -> None:
        self._message_types = message_types

        self.retrieve = async_to_raw_response_wrapper(
            message_types.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            message_types.list,
        )
        self.delete = async_to_raw_response_wrapper(
            message_types.delete,
        )
        self.discard = async_to_raw_response_wrapper(
            message_types.discard,
        )
        self.unarchive = async_to_raw_response_wrapper(
            message_types.unarchive,
        )
        self.upsert = async_to_raw_response_wrapper(
            message_types.upsert,
        )
        self.validate = async_to_raw_response_wrapper(
            message_types.validate,
        )


class MessageTypesResourceWithStreamingResponse:
    def __init__(self, message_types: MessageTypesResource) -> None:
        self._message_types = message_types

        self.retrieve = to_streamed_response_wrapper(
            message_types.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            message_types.list,
        )
        self.delete = to_streamed_response_wrapper(
            message_types.delete,
        )
        self.discard = to_streamed_response_wrapper(
            message_types.discard,
        )
        self.unarchive = to_streamed_response_wrapper(
            message_types.unarchive,
        )
        self.upsert = to_streamed_response_wrapper(
            message_types.upsert,
        )
        self.validate = to_streamed_response_wrapper(
            message_types.validate,
        )


class AsyncMessageTypesResourceWithStreamingResponse:
    def __init__(self, message_types: AsyncMessageTypesResource) -> None:
        self._message_types = message_types

        self.retrieve = async_to_streamed_response_wrapper(
            message_types.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            message_types.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            message_types.delete,
        )
        self.discard = async_to_streamed_response_wrapper(
            message_types.discard,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            message_types.unarchive,
        )
        self.upsert = async_to_streamed_response_wrapper(
            message_types.upsert,
        )
        self.validate = async_to_streamed_response_wrapper(
            message_types.validate,
        )
