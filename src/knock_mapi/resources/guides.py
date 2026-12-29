# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import overload

import httpx

from ..types import (
    guide_list_params,
    guide_upsert_params,
    guide_archive_params,
    guide_discard_params,
    guide_activate_params,
    guide_retrieve_params,
    guide_validate_params,
    guide_analytics_params,
    guide_unarchive_params,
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
from ..types.guide import Guide
from .._base_client import AsyncPaginator, make_request_options
from ..types.guide_request_param import GuideRequestParam
from ..types.guide_upsert_response import GuideUpsertResponse
from ..types.guide_archive_response import GuideArchiveResponse
from ..types.guide_discard_response import GuideDiscardResponse
from ..types.guide_activate_response import GuideActivateResponse
from ..types.guide_validate_response import GuideValidateResponse
from ..types.guide_analytics_response import GuideAnalyticsResponse
from ..types.guide_unarchive_response import GuideUnarchiveResponse

__all__ = ["GuidesResource", "AsyncGuidesResource"]


class GuidesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> GuidesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return GuidesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GuidesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return GuidesResourceWithStreamingResponse(self)

    def retrieve(
        self,
        guide_key: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        include_json_schema: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Guide:
        """Get a guide by its key.

        Args:
          annotate: Whether to annotate the resource.

        Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          include_json_schema: Whether to include a `json_schema` for each step's `values`, built from its
              message type variant.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._get(
            path_template("/v1/guides/{guide_key}", guide_key=guide_key),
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
                        "include_json_schema": include_json_schema,
                    },
                    guide_retrieve_params.GuideRetrieveParams,
                ),
            ),
            cast_to=Guide,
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
        include_json_schema: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncEntriesCursor[Guide]:
        """
        Returns a paginated list of guides available in a given environment.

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

          include_json_schema: Whether to include a `json_schema` for each step's `values`, built from its
              message type variant.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/guides",
            page=SyncEntriesCursor[Guide],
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
                        "include_json_schema": include_json_schema,
                        "limit": limit,
                    },
                    guide_list_params.GuideListParams,
                ),
            ),
            model=Guide,
        )

    @overload
    def activate(
        self,
        guide_key: str,
        *,
        status: bool,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideActivateResponse:
        """Activates (or deactivates) a guide in a given environment.

        You can either set
        the active status immediately or schedule it.

        Note: This immediately enables or disables a guide in a given environment
        without needing to go through environment promotion.

        Args:
          status: Whether to activate or deactivate the guide.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def activate(
        self,
        guide_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        from_: Union[str, datetime] | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideActivateResponse:
        """Activates (or deactivates) a guide in a given environment.

        You can either set
        the active status immediately or schedule it.

        Note: This immediately enables or disables a guide in a given environment
        without needing to go through environment promotion.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          from_: When to activate the guide. If provided, the guide will be scheduled to activate
              at this time. Must be in ISO 8601 UTC format.

          until: When to deactivate the guide. If provided, the guide will be scheduled to
              deactivate at this time. Must be in ISO 8601 UTC format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    def activate(
        self,
        guide_key: str,
        *,
        status: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        from_: Union[str, datetime] | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideActivateResponse:
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._put(
            path_template("/v1/guides/{guide_key}/activate", guide_key=guide_key),
            body=maybe_transform(
                {
                    "status": status,
                    "from_": from_,
                    "until": until,
                },
                guide_activate_params.GuideActivateParams,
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
                    guide_activate_params.GuideActivateParams,
                ),
            ),
            cast_to=GuideActivateResponse,
        )

    def analytics(
        self,
        guide_key: str,
        *,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideAnalyticsResponse:
        """
        Returns the audience size and engagement counts for one guide in an environment
        over a time range.

        The range defaults to the 14 days before `ending_at`, which defaults to now, and
        can span at most 90 days. Events are counted in whole UTC hours, so the range is
        widened to the start of the hour that `starting_at` falls in and the end of the
        hour that `ending_at` falls in, or now if that's sooner. Ranges are cut to the
        account's data retention window, and the response returns the range that was
        counted.

        Engagement counts are the approximate number of the guide's messages that
        reached each status at least once, so a message seen twice counts once. The
        audience size is counted at the time of the request, whatever the range. A guide
        that hasn't been published in the environment has no audience or messages yet,
        so its counts are zero.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to the start of the
              UTC day 14 days before `ending_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._get(
            path_template("/v1/guides/{guide_key}/analytics", guide_key=guide_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "branch": branch,
                        "ending_at": ending_at,
                        "environment": environment,
                        "starting_at": starting_at,
                    },
                    guide_analytics_params.GuideAnalyticsParams,
                ),
            ),
            cast_to=GuideAnalyticsResponse,
        )

    def archive(
        self,
        guide_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideArchiveResponse:
        """
        Archives a given guide across all environments.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._delete(
            path_template("/v1/guides/{guide_key}", guide_key=guide_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, guide_archive_params.GuideArchiveParams),
            ),
            cast_to=GuideArchiveResponse,
        )

    def discard(
        self,
        guide_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideDiscardResponse:
        """
        Discards the uncommitted changes to a guide in a given environment, returning it
        to its last committed version. Other environments aren't changed.

        Returns the guide unchanged when it has no uncommitted changes. Returns a 422
        when the guide has never been committed, or can't be changed in the environment.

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
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._put(
            path_template("/v1/guides/{guide_key}/discard", guide_key=guide_key),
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
                    guide_discard_params.GuideDiscardParams,
                ),
            ),
            cast_to=GuideDiscardResponse,
        )

    def unarchive(
        self,
        guide_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideUnarchiveResponse:
        """
        Unarchives the newest archive of a guide by key, with every copy archived
        alongside it in other environments. Each restored copy comes back inactive.

        Returns a 404 when the key isn't archived, including when an earlier or
        concurrent request already restored it. Returns a 422 with the code `key_in_use`
        when a live guide uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._put(
            path_template("/v1/guides/{guide_key}/unarchive", guide_key=guide_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, guide_unarchive_params.GuideUnarchiveParams),
            ),
            cast_to=GuideUnarchiveResponse,
        )

    def upsert(
        self,
        guide_key: str,
        *,
        guide: GuideRequestParam,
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
    ) -> GuideUpsertResponse:
        """
        Updates a guide of a given key, or creates a new one if it does not yet exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          guide: A request to create or update a guide.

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
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._put(
            path_template("/v1/guides/{guide_key}", guide_key=guide_key),
            body=maybe_transform({"guide": guide}, guide_upsert_params.GuideUpsertParams),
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
                    guide_upsert_params.GuideUpsertParams,
                ),
            ),
            cast_to=GuideUpsertResponse,
        )

    def validate(
        self,
        guide_key: str,
        *,
        guide: GuideRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideValidateResponse:
        """
        Validates a guide payload without persisting it.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          guide: A request to create or update a guide.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return self._put(
            path_template("/v1/guides/{guide_key}/validate", guide_key=guide_key),
            body=maybe_transform({"guide": guide}, guide_validate_params.GuideValidateParams),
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
                    guide_validate_params.GuideValidateParams,
                ),
            ),
            cast_to=GuideValidateResponse,
        )


class AsyncGuidesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncGuidesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncGuidesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGuidesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncGuidesResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        guide_key: str,
        *,
        annotate: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        hide_uncommitted_changes: bool | Omit = omit,
        include_json_schema: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Guide:
        """Get a guide by its key.

        Args:
          annotate: Whether to annotate the resource.

        Only used in the Knock CLI.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          hide_uncommitted_changes: Whether to hide uncommitted changes. When true, only committed changes will be
              returned. When false, both committed and uncommitted changes will be returned.

          include_json_schema: Whether to include a `json_schema` for each step's `values`, built from its
              message type variant.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._get(
            path_template("/v1/guides/{guide_key}", guide_key=guide_key),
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
                        "include_json_schema": include_json_schema,
                    },
                    guide_retrieve_params.GuideRetrieveParams,
                ),
            ),
            cast_to=Guide,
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
        include_json_schema: bool | Omit = omit,
        limit: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Guide, AsyncEntriesCursor[Guide]]:
        """
        Returns a paginated list of guides available in a given environment.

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

          include_json_schema: Whether to include a `json_schema` for each step's `values`, built from its
              message type variant.

          limit: The number of entries to fetch per-page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/guides",
            page=AsyncEntriesCursor[Guide],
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
                        "include_json_schema": include_json_schema,
                        "limit": limit,
                    },
                    guide_list_params.GuideListParams,
                ),
            ),
            model=Guide,
        )

    @overload
    async def activate(
        self,
        guide_key: str,
        *,
        status: bool,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideActivateResponse:
        """Activates (or deactivates) a guide in a given environment.

        You can either set
        the active status immediately or schedule it.

        Note: This immediately enables or disables a guide in a given environment
        without needing to go through environment promotion.

        Args:
          status: Whether to activate or deactivate the guide.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def activate(
        self,
        guide_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        from_: Union[str, datetime] | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideActivateResponse:
        """Activates (or deactivates) a guide in a given environment.

        You can either set
        the active status immediately or schedule it.

        Note: This immediately enables or disables a guide in a given environment
        without needing to go through environment promotion.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          from_: When to activate the guide. If provided, the guide will be scheduled to activate
              at this time. Must be in ISO 8601 UTC format.

          until: When to deactivate the guide. If provided, the guide will be scheduled to
              deactivate at this time. Must be in ISO 8601 UTC format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    async def activate(
        self,
        guide_key: str,
        *,
        status: bool | Omit = omit,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        from_: Union[str, datetime] | Omit = omit,
        until: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideActivateResponse:
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._put(
            path_template("/v1/guides/{guide_key}/activate", guide_key=guide_key),
            body=await async_maybe_transform(
                {
                    "status": status,
                    "from_": from_,
                    "until": until,
                },
                guide_activate_params.GuideActivateParams,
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
                    guide_activate_params.GuideActivateParams,
                ),
            ),
            cast_to=GuideActivateResponse,
        )

    async def analytics(
        self,
        guide_key: str,
        *,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideAnalyticsResponse:
        """
        Returns the audience size and engagement counts for one guide in an environment
        over a time range.

        The range defaults to the 14 days before `ending_at`, which defaults to now, and
        can span at most 90 days. Events are counted in whole UTC hours, so the range is
        widened to the start of the hour that `starting_at` falls in and the end of the
        hour that `ending_at` falls in, or now if that's sooner. Ranges are cut to the
        account's data retention window, and the response returns the range that was
        counted.

        Engagement counts are the approximate number of the guide's messages that
        reached each status at least once, so a message seen twice counts once. The
        audience size is counted at the time of the request, whatever the range. A guide
        that hasn't been published in the environment has no audience or messages yet,
        so its counts are zero.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to the start of the
              UTC day 14 days before `ending_at`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._get(
            path_template("/v1/guides/{guide_key}/analytics", guide_key=guide_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "branch": branch,
                        "ending_at": ending_at,
                        "environment": environment,
                        "starting_at": starting_at,
                    },
                    guide_analytics_params.GuideAnalyticsParams,
                ),
            ),
            cast_to=GuideAnalyticsResponse,
        )

    async def archive(
        self,
        guide_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideArchiveResponse:
        """
        Archives a given guide across all environments.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._delete(
            path_template("/v1/guides/{guide_key}", guide_key=guide_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, guide_archive_params.GuideArchiveParams
                ),
            ),
            cast_to=GuideArchiveResponse,
        )

    async def discard(
        self,
        guide_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideDiscardResponse:
        """
        Discards the uncommitted changes to a guide in a given environment, returning it
        to its last committed version. Other environments aren't changed.

        Returns the guide unchanged when it has no uncommitted changes. Returns a 422
        when the guide has never been committed, or can't be changed in the environment.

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
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._put(
            path_template("/v1/guides/{guide_key}/discard", guide_key=guide_key),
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
                    guide_discard_params.GuideDiscardParams,
                ),
            ),
            cast_to=GuideDiscardResponse,
        )

    async def unarchive(
        self,
        guide_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideUnarchiveResponse:
        """
        Unarchives the newest archive of a guide by key, with every copy archived
        alongside it in other environments. Each restored copy comes back inactive.

        Returns a 404 when the key isn't archived, including when an earlier or
        concurrent request already restored it. Returns a 422 with the code `key_in_use`
        when a live guide uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._put(
            path_template("/v1/guides/{guide_key}/unarchive", guide_key=guide_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, guide_unarchive_params.GuideUnarchiveParams
                ),
            ),
            cast_to=GuideUnarchiveResponse,
        )

    async def upsert(
        self,
        guide_key: str,
        *,
        guide: GuideRequestParam,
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
    ) -> GuideUpsertResponse:
        """
        Updates a guide of a given key, or creates a new one if it does not yet exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          guide: A request to create or update a guide.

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
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._put(
            path_template("/v1/guides/{guide_key}", guide_key=guide_key),
            body=await async_maybe_transform({"guide": guide}, guide_upsert_params.GuideUpsertParams),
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
                    guide_upsert_params.GuideUpsertParams,
                ),
            ),
            cast_to=GuideUpsertResponse,
        )

    async def validate(
        self,
        guide_key: str,
        *,
        guide: GuideRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> GuideValidateResponse:
        """
        Validates a guide payload without persisting it.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          guide: A request to create or update a guide.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not guide_key:
            raise ValueError(f"Expected a non-empty value for `guide_key` but received {guide_key!r}")
        return await self._put(
            path_template("/v1/guides/{guide_key}/validate", guide_key=guide_key),
            body=await async_maybe_transform({"guide": guide}, guide_validate_params.GuideValidateParams),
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
                    guide_validate_params.GuideValidateParams,
                ),
            ),
            cast_to=GuideValidateResponse,
        )


class GuidesResourceWithRawResponse:
    def __init__(self, guides: GuidesResource) -> None:
        self._guides = guides

        self.retrieve = to_raw_response_wrapper(
            guides.retrieve,
        )
        self.list = to_raw_response_wrapper(
            guides.list,
        )
        self.activate = to_raw_response_wrapper(
            guides.activate,
        )
        self.analytics = to_raw_response_wrapper(
            guides.analytics,
        )
        self.archive = to_raw_response_wrapper(
            guides.archive,
        )
        self.discard = to_raw_response_wrapper(
            guides.discard,
        )
        self.unarchive = to_raw_response_wrapper(
            guides.unarchive,
        )
        self.upsert = to_raw_response_wrapper(
            guides.upsert,
        )
        self.validate = to_raw_response_wrapper(
            guides.validate,
        )


class AsyncGuidesResourceWithRawResponse:
    def __init__(self, guides: AsyncGuidesResource) -> None:
        self._guides = guides

        self.retrieve = async_to_raw_response_wrapper(
            guides.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            guides.list,
        )
        self.activate = async_to_raw_response_wrapper(
            guides.activate,
        )
        self.analytics = async_to_raw_response_wrapper(
            guides.analytics,
        )
        self.archive = async_to_raw_response_wrapper(
            guides.archive,
        )
        self.discard = async_to_raw_response_wrapper(
            guides.discard,
        )
        self.unarchive = async_to_raw_response_wrapper(
            guides.unarchive,
        )
        self.upsert = async_to_raw_response_wrapper(
            guides.upsert,
        )
        self.validate = async_to_raw_response_wrapper(
            guides.validate,
        )


class GuidesResourceWithStreamingResponse:
    def __init__(self, guides: GuidesResource) -> None:
        self._guides = guides

        self.retrieve = to_streamed_response_wrapper(
            guides.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            guides.list,
        )
        self.activate = to_streamed_response_wrapper(
            guides.activate,
        )
        self.analytics = to_streamed_response_wrapper(
            guides.analytics,
        )
        self.archive = to_streamed_response_wrapper(
            guides.archive,
        )
        self.discard = to_streamed_response_wrapper(
            guides.discard,
        )
        self.unarchive = to_streamed_response_wrapper(
            guides.unarchive,
        )
        self.upsert = to_streamed_response_wrapper(
            guides.upsert,
        )
        self.validate = to_streamed_response_wrapper(
            guides.validate,
        )


class AsyncGuidesResourceWithStreamingResponse:
    def __init__(self, guides: AsyncGuidesResource) -> None:
        self._guides = guides

        self.retrieve = async_to_streamed_response_wrapper(
            guides.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            guides.list,
        )
        self.activate = async_to_streamed_response_wrapper(
            guides.activate,
        )
        self.analytics = async_to_streamed_response_wrapper(
            guides.analytics,
        )
        self.archive = async_to_streamed_response_wrapper(
            guides.archive,
        )
        self.discard = async_to_streamed_response_wrapper(
            guides.discard,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            guides.unarchive,
        )
        self.upsert = async_to_streamed_response_wrapper(
            guides.upsert,
        )
        self.validate = async_to_streamed_response_wrapper(
            guides.validate,
        )
