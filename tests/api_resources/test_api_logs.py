# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import APILog
from knock_mapi._utils import parse_datetime
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAPILogs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        api_log = client.api_logs.retrieve(
            request_id="request_id",
        )
        assert_matches_type(APILog, api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: KnockMgmt) -> None:
        api_log = client.api_logs.retrieve(
            request_id="request_id",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(APILog, api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.api_logs.with_raw_response.retrieve(
            request_id="request_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        api_log = response.parse()
        assert_matches_type(APILog, api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.api_logs.with_streaming_response.retrieve(
            request_id="request_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            api_log = response.parse()
            assert_matches_type(APILog, api_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `request_id` but received ''"):
            client.api_logs.with_raw_response.retrieve(
                request_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        api_log = client.api_logs.list()
        assert_matches_type(SyncEntriesCursor[APILog], api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        api_log = client.api_logs.list(
            after="after",
            before="before",
            branch="feature-branch",
            ending_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            endpoint_type="audiences",
            environment="development",
            limit=0,
            path="string",
            starting_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="succeeded",
        )
        assert_matches_type(SyncEntriesCursor[APILog], api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.api_logs.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        api_log = response.parse()
        assert_matches_type(SyncEntriesCursor[APILog], api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.api_logs.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            api_log = response.parse()
            assert_matches_type(SyncEntriesCursor[APILog], api_log, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAPILogs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        api_log = await async_client.api_logs.retrieve(
            request_id="request_id",
        )
        assert_matches_type(APILog, api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        api_log = await async_client.api_logs.retrieve(
            request_id="request_id",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(APILog, api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.api_logs.with_raw_response.retrieve(
            request_id="request_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        api_log = await response.parse()
        assert_matches_type(APILog, api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.api_logs.with_streaming_response.retrieve(
            request_id="request_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            api_log = await response.parse()
            assert_matches_type(APILog, api_log, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `request_id` but received ''"):
            await async_client.api_logs.with_raw_response.retrieve(
                request_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        api_log = await async_client.api_logs.list()
        assert_matches_type(AsyncEntriesCursor[APILog], api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        api_log = await async_client.api_logs.list(
            after="after",
            before="before",
            branch="feature-branch",
            ending_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            endpoint_type="audiences",
            environment="development",
            limit=0,
            path="string",
            starting_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            status="succeeded",
        )
        assert_matches_type(AsyncEntriesCursor[APILog], api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.api_logs.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        api_log = await response.parse()
        assert_matches_type(AsyncEntriesCursor[APILog], api_log, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.api_logs.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            api_log = await response.parse()
            assert_matches_type(AsyncEntriesCursor[APILog], api_log, path=["response"])

        assert cast(Any, response.is_closed) is True
