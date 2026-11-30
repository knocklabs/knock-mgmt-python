# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    Commit,
    CommitRevertResponse,
    CommitCommitAllResponse,
    CommitPromoteAllResponse,
    CommitPromoteOneResponse,
)
from knock_mapi._utils import parse_datetime
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCommits:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        commit = client.commits.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(Commit, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.commits.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = response.parse()
        assert_matches_type(Commit, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.commits.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = response.parse()
            assert_matches_type(Commit, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.commits.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        commit = client.commits.list()
        assert_matches_type(SyncEntriesCursor[Commit], commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        commit = client.commits.list(
            after="after",
            before="before",
            branch="feature-branch",
            environment="development",
            limit=0,
            promote_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            promoted=True,
            promoted_from_environment="promoted_from_environment",
            resource_id="resource_id",
            resource_type="audience",
            since=parse_datetime("2019-12-27T18:11:19.117Z"),
            until=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(SyncEntriesCursor[Commit], commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.commits.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = response.parse()
        assert_matches_type(SyncEntriesCursor[Commit], commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.commits.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = response.parse()
            assert_matches_type(SyncEntriesCursor[Commit], commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_commit_all(self, client: KnockMgmt) -> None:
        commit = client.commits.commit_all()
        assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_commit_all_with_all_params(self, client: KnockMgmt) -> None:
        commit = client.commits.commit_all(
            allow_empty=True,
            branch="feature-branch",
            commit_message="commit_message",
            environment="development",
            resource_id="resource_id",
            resource_type="audience",
        )
        assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_commit_all(self, client: KnockMgmt) -> None:
        response = client.commits.with_raw_response.commit_all()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = response.parse()
        assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_commit_all(self, client: KnockMgmt) -> None:
        with client.commits.with_streaming_response.commit_all() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = response.parse()
            assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_promote_all(self, client: KnockMgmt) -> None:
        commit = client.commits.promote_all(
            to_environment="to_environment",
        )
        assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_promote_all_with_all_params(self, client: KnockMgmt) -> None:
        commit = client.commits.promote_all(
            to_environment="to_environment",
            branch="branch",
            resource_id="resource_id",
            resource_type="audience",
        )
        assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_promote_all(self, client: KnockMgmt) -> None:
        response = client.commits.with_raw_response.promote_all(
            to_environment="to_environment",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = response.parse()
        assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_promote_all(self, client: KnockMgmt) -> None:
        with client.commits.with_streaming_response.promote_all(
            to_environment="to_environment",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = response.parse()
            assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_promote_one(self, client: KnockMgmt) -> None:
        commit = client.commits.promote_one(
            "id",
        )
        assert_matches_type(CommitPromoteOneResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_promote_one(self, client: KnockMgmt) -> None:
        response = client.commits.with_raw_response.promote_one(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = response.parse()
        assert_matches_type(CommitPromoteOneResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_promote_one(self, client: KnockMgmt) -> None:
        with client.commits.with_streaming_response.promote_one(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = response.parse()
            assert_matches_type(CommitPromoteOneResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_promote_one(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.commits.with_raw_response.promote_one(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_revert(self, client: KnockMgmt) -> None:
        commit = client.commits.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CommitRevertResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_revert_with_all_params(self, client: KnockMgmt) -> None:
        commit = client.commits.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(CommitRevertResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_revert(self, client: KnockMgmt) -> None:
        response = client.commits.with_raw_response.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = response.parse()
        assert_matches_type(CommitRevertResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_revert(self, client: KnockMgmt) -> None:
        with client.commits.with_streaming_response.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = response.parse()
            assert_matches_type(CommitRevertResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_revert(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.commits.with_raw_response.revert(
                id="",
            )


class TestAsyncCommits:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(Commit, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.commits.with_raw_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = await response.parse()
        assert_matches_type(Commit, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.commits.with_streaming_response.retrieve(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = await response.parse()
            assert_matches_type(Commit, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.commits.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.list()
        assert_matches_type(AsyncEntriesCursor[Commit], commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.list(
            after="after",
            before="before",
            branch="feature-branch",
            environment="development",
            limit=0,
            promote_group_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            promoted=True,
            promoted_from_environment="promoted_from_environment",
            resource_id="resource_id",
            resource_type="audience",
            since=parse_datetime("2019-12-27T18:11:19.117Z"),
            until=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(AsyncEntriesCursor[Commit], commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.commits.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = await response.parse()
        assert_matches_type(AsyncEntriesCursor[Commit], commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.commits.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = await response.parse()
            assert_matches_type(AsyncEntriesCursor[Commit], commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_commit_all(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.commit_all()
        assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_commit_all_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.commit_all(
            allow_empty=True,
            branch="feature-branch",
            commit_message="commit_message",
            environment="development",
            resource_id="resource_id",
            resource_type="audience",
        )
        assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_commit_all(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.commits.with_raw_response.commit_all()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = await response.parse()
        assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_commit_all(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.commits.with_streaming_response.commit_all() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = await response.parse()
            assert_matches_type(CommitCommitAllResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_promote_all(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.promote_all(
            to_environment="to_environment",
        )
        assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_promote_all_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.promote_all(
            to_environment="to_environment",
            branch="branch",
            resource_id="resource_id",
            resource_type="audience",
        )
        assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_promote_all(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.commits.with_raw_response.promote_all(
            to_environment="to_environment",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = await response.parse()
        assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_promote_all(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.commits.with_streaming_response.promote_all(
            to_environment="to_environment",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = await response.parse()
            assert_matches_type(CommitPromoteAllResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_promote_one(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.promote_one(
            "id",
        )
        assert_matches_type(CommitPromoteOneResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_promote_one(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.commits.with_raw_response.promote_one(
            "id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = await response.parse()
        assert_matches_type(CommitPromoteOneResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_promote_one(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.commits.with_streaming_response.promote_one(
            "id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = await response.parse()
            assert_matches_type(CommitPromoteOneResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_promote_one(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.commits.with_raw_response.promote_one(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_revert(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(CommitRevertResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_revert_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        commit = await async_client.commits.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(CommitRevertResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_revert(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.commits.with_raw_response.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        commit = await response.parse()
        assert_matches_type(CommitRevertResponse, commit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_revert(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.commits.with_streaming_response.revert(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            commit = await response.parse()
            assert_matches_type(CommitRevertResponse, commit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_revert(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.commits.with_raw_response.revert(
                id="",
            )
