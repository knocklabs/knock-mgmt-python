# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Literal

import httpx

from .steps import (
    StepsResource,
    AsyncStepsResource,
    StepsResourceWithRawResponse,
    AsyncStepsResourceWithRawResponse,
    StepsResourceWithStreamingResponse,
    AsyncStepsResourceWithStreamingResponse,
)
from ...types import (
    workflow_run_params,
    workflow_list_params,
    workflow_delete_params,
    workflow_upsert_params,
    workflow_discard_params,
    workflow_activate_params,
    workflow_retrieve_params,
    workflow_validate_params,
    workflow_analytics_params,
    workflow_unarchive_params,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncEntriesCursor, AsyncEntriesCursor
from ..._base_client import AsyncPaginator, make_request_options
from ...types.workflow import Workflow
from ...types.workflow_run_response import WorkflowRunResponse
from ...types.workflow_request_param import WorkflowRequestParam
from ...types.workflow_delete_response import WorkflowDeleteResponse
from ...types.workflow_upsert_response import WorkflowUpsertResponse
from ...types.workflow_discard_response import WorkflowDiscardResponse
from ...types.workflow_activate_response import WorkflowActivateResponse
from ...types.workflow_retrieve_response import WorkflowRetrieveResponse
from ...types.workflow_validate_response import WorkflowValidateResponse
from ...types.workflow_analytics_response import WorkflowAnalyticsResponse
from ...types.workflow_unarchive_response import WorkflowUnarchiveResponse

__all__ = ["WorkflowsResource", "AsyncWorkflowsResource"]


class WorkflowsResource(SyncAPIResource):
    @cached_property
    def steps(self) -> StepsResource:
        """Workflows let you express your cross-channel notification logic."""
        return StepsResource(self._client)

    @cached_property
    def with_raw_response(self) -> WorkflowsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return WorkflowsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WorkflowsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return WorkflowsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        workflow_key: str,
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
    ) -> WorkflowRetrieveResponse:
        """Retrieve a workflow by its key in a given environment.

        HTTP fetch steps omit
        `url`, `body`, `headers`, `query_params` and `signing_key` from their settings
        unless the token has the `workflows:manage` permission in the environment.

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
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._get(
            path_template("/v1/workflows/{workflow_key}", workflow_key=workflow_key),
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
                    workflow_retrieve_params.WorkflowRetrieveParams,
                ),
            ),
            cast_to=WorkflowRetrieveResponse,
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
    ) -> SyncEntriesCursor[Workflow]:
        """Returns a paginated list of workflows available in a given environment.

        The
        workflows are returned alphabetically by `key`. HTTP fetch steps omit `url`,
        `body`, `headers`, `query_params` and `signing_key` from their settings unless
        the token has the `workflows:manage` permission in the environment.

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
            "/v1/workflows",
            page=SyncEntriesCursor[Workflow],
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
                    workflow_list_params.WorkflowListParams,
                ),
            ),
            model=Workflow,
        )

    def delete(
        self,
        workflow_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowDeleteResponse:
        """
        Archives a workflow by key across all environments, not only the one in the
        request. The token needs the `workflows:manage` permission in every environment
        that holds a copy of the workflow.

        Archiving renames the workflow's key in every environment, so a new workflow can
        use the key. The archived workflow is deactivated and read-only. The response
        returns `result` with the value `success`, and the workflow with its archived
        key. Restore it with the unarchive endpoint, using its original key.

        Returns a 404 when no live workflow has the key, including when it's already
        archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._delete(
            path_template("/v1/workflows/{workflow_key}", workflow_key=workflow_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, workflow_delete_params.WorkflowDeleteParams),
            ),
            cast_to=WorkflowDeleteResponse,
        )

    def activate(
        self,
        workflow_key: str,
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
    ) -> WorkflowActivateResponse:
        """Activates (or deactivates) a workflow in a given environment.

        Read more in the
        [docs](https://docs.knock.app/concepts/workflows#workflow-status).

        Note: This immediately enables or disables a workflow in a given environment
        without needing to go through environment promotion.

        Args:
          status: Whether to activate or deactivate the workflow. Set to `true` by default, which
              will activate the workflow.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._put(
            path_template("/v1/workflows/{workflow_key}/activate", workflow_key=workflow_key),
            body=maybe_transform({"status": status}, workflow_activate_params.WorkflowActivateParams),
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
                    workflow_activate_params.WorkflowActivateParams,
                ),
            ),
            cast_to=WorkflowActivateResponse,
        )

    def analytics(
        self,
        workflow_key: str,
        *,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        interval: Literal["day", "hour"] | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        timezone: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowAnalyticsResponse:
        """
        Returns run, message, engagement, link and goal analytics for one workflow in an
        environment over a time range: totals, a series by day or hour, totals for each
        step, the most clicked links, and completions of the attached goal attributed to
        the workflow.

        With the `day` interval, the range defaults to the 14 days before `ending_at`
        and can span at most 90 days. With the `hour` interval, it defaults to the 24
        hours before `ending_at` and can span at most 7 days. `ending_at` defaults to
        now. Events are counted in whole intervals, which are days in `timezone` or UTC
        hours, so the range is widened to the start of the interval that `starting_at`
        falls in and the end of the interval that `ending_at` falls in, or now if that's
        sooner. Ranges are cut to the account's data retention window, and the response
        returns the range that was counted.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          interval: The width of each interval in the series. Defaults to `day`.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to 14 days before
              `ending_at` for the `day` interval and 24 hours before it for the `hour`
              interval.

          timezone: The IANA timezone used to bucket counts into days, and to format interval
              timestamps. Defaults to UTC.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._get(
            path_template("/v1/workflows/{workflow_key}/analytics", workflow_key=workflow_key),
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
                        "interval": interval,
                        "starting_at": starting_at,
                        "timezone": timezone,
                    },
                    workflow_analytics_params.WorkflowAnalyticsParams,
                ),
            ),
            cast_to=WorkflowAnalyticsResponse,
        )

    def discard(
        self,
        workflow_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowDiscardResponse:
        """
        Discards the uncommitted changes to a workflow in a given environment, returning
        it to its last committed version. Other environments aren't changed.

        Returns the workflow unchanged when it has no uncommitted changes. Returns a 422
        when the workflow has never been committed, or can't be changed in the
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
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._put(
            path_template("/v1/workflows/{workflow_key}/discard", workflow_key=workflow_key),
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
                    workflow_discard_params.WorkflowDiscardParams,
                ),
            ),
            cast_to=WorkflowDiscardResponse,
        )

    def run(
        self,
        workflow_key: str,
        *,
        recipients: SequenceNotStr[workflow_run_params.Recipient],
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        actor: Optional[workflow_run_params.Actor] | Omit = omit,
        cancellation_key: Optional[str] | Omit = omit,
        data: Dict[str, object] | Omit = omit,
        step_id: Optional[str] | Omit = omit,
        step_ref: Optional[str] | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowRunResponse:
        """
        Runs the latest version of a committed workflow in a given environment using the
        params provided.

        Args:
          recipients: A list of recipients to run the workflow for. Supports user IDs, object
              references, or inline identify user objects (id + optional email/name).

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          actor: The actor to reference in the the workflow run.

          cancellation_key: A key to cancel the workflow run while it is paused. Cancelling uses the
              committed workflow, so the workflow must be committed and active in the
              environment. See
              [canceling workflows](https://docs.knock.app/send-notifications/canceling-workflows).

          data: A map of data to be used in the workflow run. The structure should conform to
              the workflow's `trigger_data_json_schema` if one is defined. Available in
              templates as `{{ data.field_name }}`. See
              [trigger data validation docs](https://docs.knock.app/developer-tools/validating-trigger-data).

          step_id: The id of a message-sending channel step to run on its own. Prefer `step_ref`,
              which takes priority when both are set. Guide steps, legacy in-app steps, and
              unknown ids are rejected.

          step_ref: When set, runs only the message-sending channel step with this `ref`. Takes
              priority over `step_id`. Guide steps, legacy in-app steps, and unknown refs are
              rejected.

          tenant: The tenant to associate the workflow run with. Must not contain whitespace.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._put(
            path_template("/v1/workflows/{workflow_key}/run", workflow_key=workflow_key),
            body=maybe_transform(
                {
                    "recipients": recipients,
                    "actor": actor,
                    "cancellation_key": cancellation_key,
                    "data": data,
                    "step_id": step_id,
                    "step_ref": step_ref,
                    "tenant": tenant,
                },
                workflow_run_params.WorkflowRunParams,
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
                    workflow_run_params.WorkflowRunParams,
                ),
            ),
            cast_to=WorkflowRunResponse,
        )

    def unarchive(
        self,
        workflow_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowUnarchiveResponse:
        """
        Restores an archived workflow by its original key, with every copy archived
        alongside it in other environments. The token needs the `workflows:manage`
        permission in every environment that holds a copy of the archived workflow.

        The workflow comes back inactive with its original key, so activate it to run it
        again. When the key was archived more than once, the most recent archive in the
        environment is restored.

        Returns a 404 when the key isn't archived in the environment, including when an
        earlier or concurrent request already restored it. Returns a 422 with the code
        `key_in_use` when a live workflow uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._put(
            path_template("/v1/workflows/{workflow_key}/unarchive", workflow_key=workflow_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"environment": environment}, workflow_unarchive_params.WorkflowUnarchiveParams),
            ),
            cast_to=WorkflowUnarchiveResponse,
        )

    def upsert(
        self,
        workflow_key: str,
        *,
        workflow: WorkflowRequestParam,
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
    ) -> WorkflowUpsertResponse:
        """
        Updates a workflow of a given key, or creates a new one if it does not yet
        exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          workflow: A workflow request for upserting a workflow.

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
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._put(
            path_template("/v1/workflows/{workflow_key}", workflow_key=workflow_key),
            body=maybe_transform({"workflow": workflow}, workflow_upsert_params.WorkflowUpsertParams),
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
                    workflow_upsert_params.WorkflowUpsertParams,
                ),
            ),
            cast_to=WorkflowUpsertResponse,
        )

    def validate(
        self,
        workflow_key: str,
        *,
        workflow: WorkflowRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowValidateResponse:
        """Validates a workflow payload without persisting it.

        Some read-only fields will
        be empty as they are generated by the system when persisted.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          workflow: A workflow request for upserting a workflow.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return self._put(
            path_template("/v1/workflows/{workflow_key}/validate", workflow_key=workflow_key),
            body=maybe_transform({"workflow": workflow}, workflow_validate_params.WorkflowValidateParams),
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
                    workflow_validate_params.WorkflowValidateParams,
                ),
            ),
            cast_to=WorkflowValidateResponse,
        )


class AsyncWorkflowsResource(AsyncAPIResource):
    @cached_property
    def steps(self) -> AsyncStepsResource:
        """Workflows let you express your cross-channel notification logic."""
        return AsyncStepsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncWorkflowsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#accessing-raw-response-data-eg-headers
        """
        return AsyncWorkflowsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWorkflowsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-mgmt-python#with_streaming_response
        """
        return AsyncWorkflowsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        workflow_key: str,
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
    ) -> WorkflowRetrieveResponse:
        """Retrieve a workflow by its key in a given environment.

        HTTP fetch steps omit
        `url`, `body`, `headers`, `query_params` and `signing_key` from their settings
        unless the token has the `workflows:manage` permission in the environment.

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
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._get(
            path_template("/v1/workflows/{workflow_key}", workflow_key=workflow_key),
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
                    workflow_retrieve_params.WorkflowRetrieveParams,
                ),
            ),
            cast_to=WorkflowRetrieveResponse,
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
    ) -> AsyncPaginator[Workflow, AsyncEntriesCursor[Workflow]]:
        """Returns a paginated list of workflows available in a given environment.

        The
        workflows are returned alphabetically by `key`. HTTP fetch steps omit `url`,
        `body`, `headers`, `query_params` and `signing_key` from their settings unless
        the token has the `workflows:manage` permission in the environment.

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
            "/v1/workflows",
            page=AsyncEntriesCursor[Workflow],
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
                    workflow_list_params.WorkflowListParams,
                ),
            ),
            model=Workflow,
        )

    async def delete(
        self,
        workflow_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowDeleteResponse:
        """
        Archives a workflow by key across all environments, not only the one in the
        request. The token needs the `workflows:manage` permission in every environment
        that holds a copy of the workflow.

        Archiving renames the workflow's key in every environment, so a new workflow can
        use the key. The archived workflow is deactivated and read-only. The response
        returns `result` with the value `success`, and the workflow with its archived
        key. Restore it with the unarchive endpoint, using its original key.

        Returns a 404 when no live workflow has the key, including when it's already
        archived.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._delete(
            path_template("/v1/workflows/{workflow_key}", workflow_key=workflow_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, workflow_delete_params.WorkflowDeleteParams
                ),
            ),
            cast_to=WorkflowDeleteResponse,
        )

    async def activate(
        self,
        workflow_key: str,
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
    ) -> WorkflowActivateResponse:
        """Activates (or deactivates) a workflow in a given environment.

        Read more in the
        [docs](https://docs.knock.app/concepts/workflows#workflow-status).

        Note: This immediately enables or disables a workflow in a given environment
        without needing to go through environment promotion.

        Args:
          status: Whether to activate or deactivate the workflow. Set to `true` by default, which
              will activate the workflow.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._put(
            path_template("/v1/workflows/{workflow_key}/activate", workflow_key=workflow_key),
            body=await async_maybe_transform({"status": status}, workflow_activate_params.WorkflowActivateParams),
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
                    workflow_activate_params.WorkflowActivateParams,
                ),
            ),
            cast_to=WorkflowActivateResponse,
        )

    async def analytics(
        self,
        workflow_key: str,
        *,
        branch: str | Omit = omit,
        ending_at: Union[str, datetime] | Omit = omit,
        environment: str | Omit = omit,
        interval: Literal["day", "hour"] | Omit = omit,
        starting_at: Union[str, datetime] | Omit = omit,
        timezone: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowAnalyticsResponse:
        """
        Returns run, message, engagement, link and goal analytics for one workflow in an
        environment over a time range: totals, a series by day or hour, totals for each
        step, the most clicked links, and completions of the attached goal attributed to
        the workflow.

        With the `day` interval, the range defaults to the 14 days before `ending_at`
        and can span at most 90 days. With the `hour` interval, it defaults to the 24
        hours before `ending_at` and can span at most 7 days. `ending_at` defaults to
        now. Events are counted in whole intervals, which are days in `timezone` or UTC
        hours, so the range is widened to the start of the interval that `starting_at`
        falls in and the end of the interval that `ending_at` falls in, or now if that's
        sooner. Ranges are cut to the account's data retention window, and the response
        returns the range that was counted.

        Args:
          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          ending_at: The end of the range, as an RFC 3339 timestamp. Defaults to now.

          environment: The environment slug. When omitted, the account's default environment is used.

          interval: The width of each interval in the series. Defaults to `day`.

          starting_at: The start of the range, as an RFC 3339 timestamp. Defaults to 14 days before
              `ending_at` for the `day` interval and 24 hours before it for the `hour`
              interval.

          timezone: The IANA timezone used to bucket counts into days, and to format interval
              timestamps. Defaults to UTC.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._get(
            path_template("/v1/workflows/{workflow_key}/analytics", workflow_key=workflow_key),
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
                        "interval": interval,
                        "starting_at": starting_at,
                        "timezone": timezone,
                    },
                    workflow_analytics_params.WorkflowAnalyticsParams,
                ),
            ),
            cast_to=WorkflowAnalyticsResponse,
        )

    async def discard(
        self,
        workflow_key: str,
        *,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowDiscardResponse:
        """
        Discards the uncommitted changes to a workflow in a given environment, returning
        it to its last committed version. Other environments aren't changed.

        Returns the workflow unchanged when it has no uncommitted changes. Returns a 422
        when the workflow has never been committed, or can't be changed in the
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
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._put(
            path_template("/v1/workflows/{workflow_key}/discard", workflow_key=workflow_key),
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
                    workflow_discard_params.WorkflowDiscardParams,
                ),
            ),
            cast_to=WorkflowDiscardResponse,
        )

    async def run(
        self,
        workflow_key: str,
        *,
        recipients: SequenceNotStr[workflow_run_params.Recipient],
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        actor: Optional[workflow_run_params.Actor] | Omit = omit,
        cancellation_key: Optional[str] | Omit = omit,
        data: Dict[str, object] | Omit = omit,
        step_id: Optional[str] | Omit = omit,
        step_ref: Optional[str] | Omit = omit,
        tenant: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowRunResponse:
        """
        Runs the latest version of a committed workflow in a given environment using the
        params provided.

        Args:
          recipients: A list of recipients to run the workflow for. Supports user IDs, object
              references, or inline identify user objects (id + optional email/name).

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          actor: The actor to reference in the the workflow run.

          cancellation_key: A key to cancel the workflow run while it is paused. Cancelling uses the
              committed workflow, so the workflow must be committed and active in the
              environment. See
              [canceling workflows](https://docs.knock.app/send-notifications/canceling-workflows).

          data: A map of data to be used in the workflow run. The structure should conform to
              the workflow's `trigger_data_json_schema` if one is defined. Available in
              templates as `{{ data.field_name }}`. See
              [trigger data validation docs](https://docs.knock.app/developer-tools/validating-trigger-data).

          step_id: The id of a message-sending channel step to run on its own. Prefer `step_ref`,
              which takes priority when both are set. Guide steps, legacy in-app steps, and
              unknown ids are rejected.

          step_ref: When set, runs only the message-sending channel step with this `ref`. Takes
              priority over `step_id`. Guide steps, legacy in-app steps, and unknown refs are
              rejected.

          tenant: The tenant to associate the workflow run with. Must not contain whitespace.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._put(
            path_template("/v1/workflows/{workflow_key}/run", workflow_key=workflow_key),
            body=await async_maybe_transform(
                {
                    "recipients": recipients,
                    "actor": actor,
                    "cancellation_key": cancellation_key,
                    "data": data,
                    "step_id": step_id,
                    "step_ref": step_ref,
                    "tenant": tenant,
                },
                workflow_run_params.WorkflowRunParams,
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
                    workflow_run_params.WorkflowRunParams,
                ),
            ),
            cast_to=WorkflowRunResponse,
        )

    async def unarchive(
        self,
        workflow_key: str,
        *,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowUnarchiveResponse:
        """
        Restores an archived workflow by its original key, with every copy archived
        alongside it in other environments. The token needs the `workflows:manage`
        permission in every environment that holds a copy of the archived workflow.

        The workflow comes back inactive with its original key, so activate it to run it
        again. When the key was archived more than once, the most recent archive in the
        environment is restored.

        Returns a 404 when the key isn't archived in the environment, including when an
        earlier or concurrent request already restored it. Returns a 422 with the code
        `key_in_use` when a live workflow uses the key.

        Args:
          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._put(
            path_template("/v1/workflows/{workflow_key}/unarchive", workflow_key=workflow_key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"environment": environment}, workflow_unarchive_params.WorkflowUnarchiveParams
                ),
            ),
            cast_to=WorkflowUnarchiveResponse,
        )

    async def upsert(
        self,
        workflow_key: str,
        *,
        workflow: WorkflowRequestParam,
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
    ) -> WorkflowUpsertResponse:
        """
        Updates a workflow of a given key, or creates a new one if it does not yet
        exist.

        The write targets the environment in the request. Accounts that allow writes in
        every environment can create and update in that environment. Pass force to write
        outside the request's origin environment. When writes are limited to
        development, this endpoint accepts the development environment unless force is
        set.

        Args:
          workflow: A workflow request for upserting a workflow.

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
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._put(
            path_template("/v1/workflows/{workflow_key}", workflow_key=workflow_key),
            body=await async_maybe_transform({"workflow": workflow}, workflow_upsert_params.WorkflowUpsertParams),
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
                    workflow_upsert_params.WorkflowUpsertParams,
                ),
            ),
            cast_to=WorkflowUpsertResponse,
        )

    async def validate(
        self,
        workflow_key: str,
        *,
        workflow: WorkflowRequestParam,
        branch: str | Omit = omit,
        environment: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WorkflowValidateResponse:
        """Validates a workflow payload without persisting it.

        Some read-only fields will
        be empty as they are generated by the system when persisted.

        Validation uses the environment in the request. Accounts that allow writes in
        every environment can validate in that environment. When writes are limited to
        development, this endpoint accepts the development environment.

        Args:
          workflow: A workflow request for upserting a workflow.

          branch: The slug of a branch to use. When `environment` is omitted, the branch is
              resolved from Development after the account default is injected. When
              `environment` is supplied, it must be `"development"`.

          environment: The environment slug. When omitted, the account's default environment is used.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not workflow_key:
            raise ValueError(f"Expected a non-empty value for `workflow_key` but received {workflow_key!r}")
        return await self._put(
            path_template("/v1/workflows/{workflow_key}/validate", workflow_key=workflow_key),
            body=await async_maybe_transform({"workflow": workflow}, workflow_validate_params.WorkflowValidateParams),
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
                    workflow_validate_params.WorkflowValidateParams,
                ),
            ),
            cast_to=WorkflowValidateResponse,
        )


class WorkflowsResourceWithRawResponse:
    def __init__(self, workflows: WorkflowsResource) -> None:
        self._workflows = workflows

        self.retrieve = to_raw_response_wrapper(
            workflows.retrieve,
        )
        self.list = to_raw_response_wrapper(
            workflows.list,
        )
        self.delete = to_raw_response_wrapper(
            workflows.delete,
        )
        self.activate = to_raw_response_wrapper(
            workflows.activate,
        )
        self.analytics = to_raw_response_wrapper(
            workflows.analytics,
        )
        self.discard = to_raw_response_wrapper(
            workflows.discard,
        )
        self.run = to_raw_response_wrapper(
            workflows.run,
        )
        self.unarchive = to_raw_response_wrapper(
            workflows.unarchive,
        )
        self.upsert = to_raw_response_wrapper(
            workflows.upsert,
        )
        self.validate = to_raw_response_wrapper(
            workflows.validate,
        )

    @cached_property
    def steps(self) -> StepsResourceWithRawResponse:
        """Workflows let you express your cross-channel notification logic."""
        return StepsResourceWithRawResponse(self._workflows.steps)


class AsyncWorkflowsResourceWithRawResponse:
    def __init__(self, workflows: AsyncWorkflowsResource) -> None:
        self._workflows = workflows

        self.retrieve = async_to_raw_response_wrapper(
            workflows.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            workflows.list,
        )
        self.delete = async_to_raw_response_wrapper(
            workflows.delete,
        )
        self.activate = async_to_raw_response_wrapper(
            workflows.activate,
        )
        self.analytics = async_to_raw_response_wrapper(
            workflows.analytics,
        )
        self.discard = async_to_raw_response_wrapper(
            workflows.discard,
        )
        self.run = async_to_raw_response_wrapper(
            workflows.run,
        )
        self.unarchive = async_to_raw_response_wrapper(
            workflows.unarchive,
        )
        self.upsert = async_to_raw_response_wrapper(
            workflows.upsert,
        )
        self.validate = async_to_raw_response_wrapper(
            workflows.validate,
        )

    @cached_property
    def steps(self) -> AsyncStepsResourceWithRawResponse:
        """Workflows let you express your cross-channel notification logic."""
        return AsyncStepsResourceWithRawResponse(self._workflows.steps)


class WorkflowsResourceWithStreamingResponse:
    def __init__(self, workflows: WorkflowsResource) -> None:
        self._workflows = workflows

        self.retrieve = to_streamed_response_wrapper(
            workflows.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            workflows.list,
        )
        self.delete = to_streamed_response_wrapper(
            workflows.delete,
        )
        self.activate = to_streamed_response_wrapper(
            workflows.activate,
        )
        self.analytics = to_streamed_response_wrapper(
            workflows.analytics,
        )
        self.discard = to_streamed_response_wrapper(
            workflows.discard,
        )
        self.run = to_streamed_response_wrapper(
            workflows.run,
        )
        self.unarchive = to_streamed_response_wrapper(
            workflows.unarchive,
        )
        self.upsert = to_streamed_response_wrapper(
            workflows.upsert,
        )
        self.validate = to_streamed_response_wrapper(
            workflows.validate,
        )

    @cached_property
    def steps(self) -> StepsResourceWithStreamingResponse:
        """Workflows let you express your cross-channel notification logic."""
        return StepsResourceWithStreamingResponse(self._workflows.steps)


class AsyncWorkflowsResourceWithStreamingResponse:
    def __init__(self, workflows: AsyncWorkflowsResource) -> None:
        self._workflows = workflows

        self.retrieve = async_to_streamed_response_wrapper(
            workflows.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            workflows.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            workflows.delete,
        )
        self.activate = async_to_streamed_response_wrapper(
            workflows.activate,
        )
        self.analytics = async_to_streamed_response_wrapper(
            workflows.analytics,
        )
        self.discard = async_to_streamed_response_wrapper(
            workflows.discard,
        )
        self.run = async_to_streamed_response_wrapper(
            workflows.run,
        )
        self.unarchive = async_to_streamed_response_wrapper(
            workflows.unarchive,
        )
        self.upsert = async_to_streamed_response_wrapper(
            workflows.upsert,
        )
        self.validate = async_to_streamed_response_wrapper(
            workflows.validate,
        )

    @cached_property
    def steps(self) -> AsyncStepsResourceWithStreamingResponse:
        """Workflows let you express your cross-channel notification logic."""
        return AsyncStepsResourceWithStreamingResponse(self._workflows.steps)
