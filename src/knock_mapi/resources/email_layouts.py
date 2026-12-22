# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional

import httpx

from ..types import (
    email_layout_list_params,
    email_layout_delete_params,
    email_layout_upsert_params,
    email_layout_default_params,
    email_layout_discard_params,
    email_layout_preview_params,
    email_layout_retrieve_params,
    email_layout_validate_params,
    email_layout_unarchive_params,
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
from ..types.email_layout import EmailLayout
from ..types.email_layout_request_param import EmailLayoutRequestParam
from ..types.email_layout_delete_response import EmailLayoutDeleteResponse
from ..types.email_layout_upsert_response import EmailLayoutUpsertResponse
from ..types.email_layout_default_response import EmailLayoutDefaultResponse
from ..types.email_layout_discard_response import EmailLayoutDiscardResponse
from ..types.email_layout_preview_response import EmailLayoutPreviewResponse
from ..types.email_layout_validate_response import EmailLayoutValidateResponse
from ..types.email_layout_unarchive_response import EmailLayoutUnarchiveResponse
from ..types.shared_params.recipient_reference import RecipientReference

__all__ = ["EmailLayoutsResource", "AsyncEmailLayoutsResource"]


class EmailLayoutsResource(SyncAPIResource):
    """Email layouts wrap your email templates and provide a consistent look and feel."""

    @cached_property
    def with_raw_response(self) -> EmailLayoutsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return EmailLayoutsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EmailLayoutsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return EmailLayoutsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        email_layout_key: str,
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
    ) -> EmailLayout:
        """
        Retrieve an email layout by its key, in a given environment.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._get(
            path_template("/v1/email_layouts/{email_layout_key}", email_layout_key=email_layout_key),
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
                    email_layout_retrieve_params.EmailLayoutRetrieveParams,
                ),
            ),
            cast_to=EmailLayout,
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
    ) -> SyncEntriesCursor[EmailLayout]:
        """
        Returns a paginated list of email layouts available in a given environment.

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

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
            "/v1/email_layouts",
            page=SyncEntriesCursor[EmailLayout],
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
                    email_layout_list_params.EmailLayoutListParams,
                ),
            ),
            model=EmailLayout,
        )

    def delete(
        self,
        email_layout_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutDeleteResponse:
        """
        Archives an email layout by key across all environments, not only the one in the
        request. The token needs the `email_layouts:manage` permission in every
        environment that holds a copy of the layout.

        Archiving renames the layout's key in every environment, so a new layout can use
        the key. Restore it with the unarchive endpoint, using its original key.

        Returns a 422 with the code `email_layout_is_default` while the layout is the
        default layout in any environment. Set another layout as the default there
        first. Returns a 422 with the code `email_layout_in_use` while a workflow or an
        unsent broadcast in any environment uses the layout. Remove it from them first.
        Returns a 404 when no live layout has the key, including when it's already
        archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._delete(
            path_template("/v1/email_layouts/{email_layout_key}", email_layout_key=email_layout_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, email_layout_delete_params.EmailLayoutDeleteParams),
            ),
            cast_to=EmailLayoutDeleteResponse,
        )

    def default(
        self,
        email_layout_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutDefaultResponse:
        """
        Makes an email layout the default layout of a given environment or branch, in
        place of the current default. Email steps without a layout of their own use the
        default layout.

        The default is set per environment and takes effect right away. It isn't part of
        the layout's versions, so there's nothing to commit. When the layout is next
        promoted, the destination environment takes its default setting.

        Returns the email layout unchanged when it's already the default. Returns a 422
        when the layout can't be changed in the environment.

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
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._put(
            path_template("/v1/email_layouts/{email_layout_key}/default", email_layout_key=email_layout_key),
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
                    email_layout_default_params.EmailLayoutDefaultParams,
                ),
            ),
            cast_to=EmailLayoutDefaultResponse,
        )

    def discard(
        self,
        email_layout_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutDiscardResponse:
        """
        Discards the uncommitted changes to an email layout in a given environment or
        branch, returning it to its last committed version. Other environments aren't
        changed.

        Returns the email layout unchanged when it has no uncommitted changes. Returns a
        422 when the layout has never been committed, or can't be changed in the
        environment.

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
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._put(
            path_template("/v1/email_layouts/{email_layout_key}/discard", email_layout_key=email_layout_key),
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
                    email_layout_discard_params.EmailLayoutDiscardParams,
                ),
            ),
            cast_to=EmailLayoutDiscardResponse,
        )

    def preview(
        self,
        *,
        email_layout: EmailLayoutRequestParam,
        recipient: RecipientReference,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        actor: Optional[RecipientReference] | Omit = omit,
        data: Dict[str, object] | Omit = omit,
        tenant: Optional[str] | Omit = omit,
        workflow: Optional[email_layout_preview_params.Workflow] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutPreviewResponse:
        """
        Renders an email layout preview, without requiring a layout to be persisted
        within Knock. This is useful for previewing layouts in isolation, before saving
        them.

        Args:
          email_layout: A request to update or create an email layout.

          recipient: A recipient reference, used when referencing a recipient by either their ID (for
              a user), or by a reference for an object.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          actor: A recipient reference, used when referencing a recipient by either their ID (for
              a user), or by a reference for an object.

          data: The data to pass to the layout for rendering.

          tenant: The tenant to associate with the preview. Must not contain whitespace.

          workflow: Optional workflow context for variable hydration. When provided,
              recipient/actor/tenant are resolved via Knock.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/email_layouts/preview",
            body=maybe_transform(
                {
                    "email_layout": email_layout,
                    "recipient": recipient,
                    "actor": actor,
                    "data": data,
                    "tenant": tenant,
                    "workflow": workflow,
                },
                email_layout_preview_params.EmailLayoutPreviewParams,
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
                    email_layout_preview_params.EmailLayoutPreviewParams,
                ),
            ),
            cast_to=EmailLayoutPreviewResponse,
        )

    def unarchive(
        self,
        email_layout_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutUnarchiveResponse:
        """
        Restores an archived email layout by its original key, with every copy archived
        alongside it in other environments. The token needs the `email_layouts:manage`
        permission in every environment that holds a copy of the archived layout.

        When the key was archived more than once, the most recent archive in the
        environment is restored. A copy that was the default layout stays the default,
        unless its environment has another default now.

        Returns a 404 when the key isn't archived in the environment, including when an
        earlier or concurrent request already restored it. Returns a 422 with the code
        `key_in_use` when a live email layout uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._put(
            path_template("/v1/email_layouts/{email_layout_key}/unarchive", email_layout_key=email_layout_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"environment": environment}, email_layout_unarchive_params.EmailLayoutUnarchiveParams
                ),
            ),
            cast_to=EmailLayoutUnarchiveResponse,
        )

    def upsert(
        self,
        email_layout_key: str,
        *,
        email_layout: EmailLayoutRequestParam,
        allow_empty: bool | Omit = omit,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        commit: bool | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        force: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutUpsertResponse:
        """
        Updates an email layout, or creates a new one if it does not yet exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          email_layout: A request to update or create an email layout.

          allow_empty: When used with commit, creates a new version with identical content and commits
              it if there are no unpublished changes.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          commit: Whether to commit the resource at the same time as modifying it.

          commit_message: The message to commit the resource with, only used if `commit` is `true`.

          environment: The environment slug. When omitted, the account's default environment is used.

          force: When set to true, forces the upsert to override existing content regardless of
              environment restrictions. This bypasses the development-only environment check
              and origin environment checks.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._put(
            path_template("/v1/email_layouts/{email_layout_key}", email_layout_key=email_layout_key),
            body=maybe_transform({"email_layout": email_layout}, email_layout_upsert_params.EmailLayoutUpsertParams),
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
                    },
                    email_layout_upsert_params.EmailLayoutUpsertParams,
                ),
            ),
            cast_to=EmailLayoutUpsertResponse,
        )

    def validate(
        self,
        email_layout_key: str,
        *,
        email_layout: EmailLayoutRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutValidateResponse:
        """
        Validates an email layout payload without persisting it.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          email_layout: A request to update or create an email layout.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return self._put(
            path_template("/v1/email_layouts/{email_layout_key}/validate", email_layout_key=email_layout_key),
            body=maybe_transform(
                {"email_layout": email_layout}, email_layout_validate_params.EmailLayoutValidateParams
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
                    email_layout_validate_params.EmailLayoutValidateParams,
                ),
            ),
            cast_to=EmailLayoutValidateResponse,
        )


class AsyncEmailLayoutsResource(AsyncAPIResource):
    """Email layouts wrap your email templates and provide a consistent look and feel."""

    @cached_property
    def with_raw_response(self) -> AsyncEmailLayoutsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncEmailLayoutsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEmailLayoutsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncEmailLayoutsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        email_layout_key: str,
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
    ) -> EmailLayout:
        """
        Retrieve an email layout by its key, in a given environment.

        Args:
          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._get(
            path_template("/v1/email_layouts/{email_layout_key}", email_layout_key=email_layout_key),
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
                    email_layout_retrieve_params.EmailLayoutRetrieveParams,
                ),
            ),
            cast_to=EmailLayout,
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
    ) -> AsyncPaginator[EmailLayout, AsyncEntriesCursor[EmailLayout]]:
        """
        Returns a paginated list of email layouts available in a given environment.

        Args:
          after: The cursor to fetch entries after.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          before: The cursor to fetch entries before.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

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
            "/v1/email_layouts",
            page=AsyncEntriesCursor[EmailLayout],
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
                    email_layout_list_params.EmailLayoutListParams,
                ),
            ),
            model=EmailLayout,
        )

    async def delete(
        self,
        email_layout_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutDeleteResponse:
        """
        Archives an email layout by key across all environments, not only the one in the
        request. The token needs the `email_layouts:manage` permission in every
        environment that holds a copy of the layout.

        Archiving renames the layout's key in every environment, so a new layout can use
        the key. Restore it with the unarchive endpoint, using its original key.

        Returns a 422 with the code `email_layout_is_default` while the layout is the
        default layout in any environment. Set another layout as the default there
        first. Returns a 422 with the code `email_layout_in_use` while a workflow or an
        unsent broadcast in any environment uses the layout. Remove it from them first.
        Returns a 404 when no live layout has the key, including when it's already
        archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._delete(
            path_template("/v1/email_layouts/{email_layout_key}", email_layout_key=email_layout_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, email_layout_delete_params.EmailLayoutDeleteParams
                ),
            ),
            cast_to=EmailLayoutDeleteResponse,
        )

    async def default(
        self,
        email_layout_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutDefaultResponse:
        """
        Makes an email layout the default layout of a given environment or branch, in
        place of the current default. Email steps without a layout of their own use the
        default layout.

        The default is set per environment and takes effect right away. It isn't part of
        the layout's versions, so there's nothing to commit. When the layout is next
        promoted, the destination environment takes its default setting.

        Returns the email layout unchanged when it's already the default. Returns a 422
        when the layout can't be changed in the environment.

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
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._put(
            path_template("/v1/email_layouts/{email_layout_key}/default", email_layout_key=email_layout_key),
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
                    email_layout_default_params.EmailLayoutDefaultParams,
                ),
            ),
            cast_to=EmailLayoutDefaultResponse,
        )

    async def discard(
        self,
        email_layout_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutDiscardResponse:
        """
        Discards the uncommitted changes to an email layout in a given environment or
        branch, returning it to its last committed version. Other environments aren't
        changed.

        Returns the email layout unchanged when it has no uncommitted changes. Returns a
        422 when the layout has never been committed, or can't be changed in the
        environment.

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
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._put(
            path_template("/v1/email_layouts/{email_layout_key}/discard", email_layout_key=email_layout_key),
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
                    email_layout_discard_params.EmailLayoutDiscardParams,
                ),
            ),
            cast_to=EmailLayoutDiscardResponse,
        )

    async def preview(
        self,
        *,
        email_layout: EmailLayoutRequestParam,
        recipient: RecipientReference,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        actor: Optional[RecipientReference] | Omit = omit,
        data: Dict[str, object] | Omit = omit,
        tenant: Optional[str] | Omit = omit,
        workflow: Optional[email_layout_preview_params.Workflow] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutPreviewResponse:
        """
        Renders an email layout preview, without requiring a layout to be persisted
        within Knock. This is useful for previewing layouts in isolation, before saving
        them.

        Args:
          email_layout: A request to update or create an email layout.

          recipient: A recipient reference, used when referencing a recipient by either their ID (for
              a user), or by a reference for an object.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          actor: A recipient reference, used when referencing a recipient by either their ID (for
              a user), or by a reference for an object.

          data: The data to pass to the layout for rendering.

          tenant: The tenant to associate with the preview. Must not contain whitespace.

          workflow: Optional workflow context for variable hydration. When provided,
              recipient/actor/tenant are resolved via Knock.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/email_layouts/preview",
            body=await async_maybe_transform(
                {
                    "email_layout": email_layout,
                    "recipient": recipient,
                    "actor": actor,
                    "data": data,
                    "tenant": tenant,
                    "workflow": workflow,
                },
                email_layout_preview_params.EmailLayoutPreviewParams,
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
                    email_layout_preview_params.EmailLayoutPreviewParams,
                ),
            ),
            cast_to=EmailLayoutPreviewResponse,
        )

    async def unarchive(
        self,
        email_layout_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutUnarchiveResponse:
        """
        Restores an archived email layout by its original key, with every copy archived
        alongside it in other environments. The token needs the `email_layouts:manage`
        permission in every environment that holds a copy of the archived layout.

        When the key was archived more than once, the most recent archive in the
        environment is restored. A copy that was the default layout stays the default,
        unless its environment has another default now.

        Returns a 404 when the key isn't archived in the environment, including when an
        earlier or concurrent request already restored it. Returns a 422 with the code
        `key_in_use` when a live email layout uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._put(
            path_template("/v1/email_layouts/{email_layout_key}/unarchive", email_layout_key=email_layout_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, email_layout_unarchive_params.EmailLayoutUnarchiveParams
                ),
            ),
            cast_to=EmailLayoutUnarchiveResponse,
        )

    async def upsert(
        self,
        email_layout_key: str,
        *,
        email_layout: EmailLayoutRequestParam,
        allow_empty: bool | Omit = omit,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        commit: bool | Omit = omit,
        commit_message: str | Omit = omit,
        environment: str | Omit = omit,
        force: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutUpsertResponse:
        """
        Updates an email layout, or creates a new one if it does not yet exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          email_layout: A request to update or create an email layout.

          allow_empty: When used with commit, creates a new version with identical content and commits
              it if there are no unpublished changes.

          annotate: Whether to annotate the resource. Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          commit: Whether to commit the resource at the same time as modifying it.

          commit_message: The message to commit the resource with, only used if `commit` is `true`.

          environment: The environment slug. When omitted, the account's default environment is used.

          force: When set to true, forces the upsert to override existing content regardless of
              environment restrictions. This bypasses the development-only environment check
              and origin environment checks.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._put(
            path_template("/v1/email_layouts/{email_layout_key}", email_layout_key=email_layout_key),
            body=await async_maybe_transform(
                {"email_layout": email_layout}, email_layout_upsert_params.EmailLayoutUpsertParams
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
                    },
                    email_layout_upsert_params.EmailLayoutUpsertParams,
                ),
            ),
            cast_to=EmailLayoutUpsertResponse,
        )

    async def validate(
        self,
        email_layout_key: str,
        *,
        email_layout: EmailLayoutRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmailLayoutValidateResponse:
        """
        Validates an email layout payload without persisting it.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          email_layout: A request to update or create an email layout.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not email_layout_key:
            raise ValueError(f"Expected a non-empty value for `email_layout_key` but received {email_layout_key!r}")
        return await self._put(
            path_template("/v1/email_layouts/{email_layout_key}/validate", email_layout_key=email_layout_key),
            body=await async_maybe_transform(
                {"email_layout": email_layout}, email_layout_validate_params.EmailLayoutValidateParams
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
                    email_layout_validate_params.EmailLayoutValidateParams,
                ),
            ),
            cast_to=EmailLayoutValidateResponse,
        )


class EmailLayoutsResourceWithRawResponse:
    def __init__(self, email_layouts: EmailLayoutsResource) -> None:
        self._email_layouts = email_layouts

        self.retrieve = to_raw_response_wrapper(
            email_layouts.retrieve,
        )
        self.list = to_raw_response_wrapper(
            email_layouts.list,
        )
        self.delete = to_raw_response_wrapper(
            email_layouts.delete,
        )
        self.default = to_raw_response_wrapper(
            email_layouts.default,
        )
        self.discard = to_raw_response_wrapper(
            email_layouts.discard,
        )
        self.preview = to_raw_response_wrapper(
            email_layouts.preview,
        )
        self.unarchive = to_raw_response_wrapper(
            email_layouts.unarchive,
        )
        self.upsert = to_raw_response_wrapper(
            email_layouts.upsert,
        )
        self.validate = to_raw_response_wrapper(
            email_layouts.validate,
        )


class AsyncEmailLayoutsResourceWithRawResponse:
    def __init__(self, email_layouts: AsyncEmailLayoutsResource) -> None:
        self._email_layouts = email_layouts

        self.retrieve = async_to_raw_response_wrapper(
            email_layouts.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            email_layouts.list,
        )
        self.delete = async_to_raw_response_wrapper(
            email_layouts.delete,
        )
        self.default = async_to_raw_response_wrapper(
            email_layouts.default,
        )
        self.discard = async_to_raw_response_wrapper(
            email_layouts.discard,
        )
        self.preview = async_to_raw_response_wrapper(
            email_layouts.preview,
        )
        self.unarchive = async_to_raw_response_wrapper(
            email_layouts.unarchive,
        )
        self.upsert = async_to_raw_response_wrapper(
            email_layouts.upsert,
        )
        self.validate = async_to_raw_response_wrapper(
            email_layouts.validate,
        )


class EmailLayoutsResourceWithStreamingResponse:
    def __init__(self, email_layouts: EmailLayoutsResource) -> None:
        self._email_layouts = email_layouts

        self.retrieve = to_streamed_response_wrapper(
            email_layouts.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            email_layouts.list,
        )
        self.delete = to_streamed_response_wrapper(
            email_layouts.delete,
        )
        self.default = to_streamed_response_wrapper(
            email_layouts.default,
        )
        self.discard = to_streamed_response_wrapper(
            email_layouts.discard,
        )
        self.preview = to_streamed_response_wrapper(
            email_layouts.preview,
        )
        self.unarchive = to_streamed_response_wrapper(
            email_layouts.unarchive,
        )
        self.upsert = to_streamed_response_wrapper(
            email_layouts.upsert,
        )
        self.validate = to_streamed_response_wrapper(
            email_layouts.validate,
        )


class AsyncEmailLayoutsResourceWithStreamingResponse:
    def __init__(self, email_layouts: AsyncEmailLayoutsResource) -> None:
        self._email_layouts = email_layouts

        self.retrieve = async_to_streamed_response_wrapper(
            email_layouts.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            email_layouts.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            email_layouts.delete,
        )
        self.default = async_to_streamed_response_wrapper(
            email_layouts.default,
        )
        self.discard = async_to_streamed_response_wrapper(
            email_layouts.discard,
        )
        self.preview = async_to_streamed_response_wrapper(
            email_layouts.preview,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            email_layouts.unarchive,
        )
        self.upsert = async_to_streamed_response_wrapper(
            email_layouts.upsert,
        )
        self.validate = async_to_streamed_response_wrapper(
            email_layouts.validate,
        )
