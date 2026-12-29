# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import AnalyticsMessagesResponse
from knock_mapi._utils import parse_datetime

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAnalytics:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_messages(self, client: KnockMgmt) -> None:
        analytics = client.analytics.messages()
        assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_messages_with_all_params(self, client: KnockMgmt) -> None:
        analytics = client.analytics.messages(
            branch="feature-branch",
            broadcast="string",
            channel="string",
            channel_type="email",
            delivery_status="sent",
            ending_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            environment="development",
            guide="string",
            starting_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            tenant="string",
            timezone="America/New_York",
            workflow="string",
        )
        assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_messages(self, client: KnockMgmt) -> None:
        response = client.analytics.with_raw_response.messages()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        analytics = response.parse()
        assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_messages(self, client: KnockMgmt) -> None:
        with client.analytics.with_streaming_response.messages() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            analytics = response.parse()
            assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncAnalytics:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_messages(self, async_client: AsyncKnockMgmt) -> None:
        analytics = await async_client.analytics.messages()
        assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_messages_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        analytics = await async_client.analytics.messages(
            branch="feature-branch",
            broadcast="string",
            channel="string",
            channel_type="email",
            delivery_status="sent",
            ending_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            environment="development",
            guide="string",
            starting_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            tenant="string",
            timezone="America/New_York",
            workflow="string",
        )
        assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_messages(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.analytics.with_raw_response.messages()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        analytics = await response.parse()
        assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_messages(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.analytics.with_streaming_response.messages() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            analytics = await response.parse()
            assert_matches_type(AnalyticsMessagesResponse, analytics, path=["response"])

        assert cast(Any, response.is_closed) is True
