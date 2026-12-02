# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    GuideGroup,
    GuideGroupListResponse,
    GuideGroupUpdateResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestGuideGroups:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        guide_group = client.guide_groups.retrieve(
            guide_group_key="guide_group_key",
        )
        assert_matches_type(GuideGroup, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: KnockMgmt) -> None:
        guide_group = client.guide_groups.retrieve(
            guide_group_key="guide_group_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(GuideGroup, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.guide_groups.with_raw_response.retrieve(
            guide_group_key="guide_group_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        guide_group = response.parse()
        assert_matches_type(GuideGroup, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.guide_groups.with_streaming_response.retrieve(
            guide_group_key="guide_group_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            guide_group = response.parse()
            assert_matches_type(GuideGroup, guide_group, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `guide_group_key` but received ''"):
            client.guide_groups.with_raw_response.retrieve(
                guide_group_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: KnockMgmt) -> None:
        guide_group = client.guide_groups.update(
            guide_group_key="guide_group_key",
            guide_group={},
        )
        assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: KnockMgmt) -> None:
        guide_group = client.guide_groups.update(
            guide_group_key="guide_group_key",
            guide_group={
                "display_interval": {
                    "unit": "minutes",
                    "value": 30,
                },
                "display_sequence": {
                    "throttled": ["changelog-banner"],
                    "unthrottled": ["welcome-modal"],
                },
                "preview_url": "https://app.example.com/preview",
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: KnockMgmt) -> None:
        response = client.guide_groups.with_raw_response.update(
            guide_group_key="guide_group_key",
            guide_group={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        guide_group = response.parse()
        assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: KnockMgmt) -> None:
        with client.guide_groups.with_streaming_response.update(
            guide_group_key="guide_group_key",
            guide_group={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            guide_group = response.parse()
            assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `guide_group_key` but received ''"):
            client.guide_groups.with_raw_response.update(
                guide_group_key="",
                guide_group={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        guide_group = client.guide_groups.list()
        assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        guide_group = client.guide_groups.list(
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.guide_groups.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        guide_group = response.parse()
        assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.guide_groups.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            guide_group = response.parse()
            assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncGuideGroups:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        guide_group = await async_client.guide_groups.retrieve(
            guide_group_key="guide_group_key",
        )
        assert_matches_type(GuideGroup, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        guide_group = await async_client.guide_groups.retrieve(
            guide_group_key="guide_group_key",
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(GuideGroup, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.guide_groups.with_raw_response.retrieve(
            guide_group_key="guide_group_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        guide_group = await response.parse()
        assert_matches_type(GuideGroup, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.guide_groups.with_streaming_response.retrieve(
            guide_group_key="guide_group_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            guide_group = await response.parse()
            assert_matches_type(GuideGroup, guide_group, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `guide_group_key` but received ''"):
            await async_client.guide_groups.with_raw_response.retrieve(
                guide_group_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncKnockMgmt) -> None:
        guide_group = await async_client.guide_groups.update(
            guide_group_key="guide_group_key",
            guide_group={},
        )
        assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        guide_group = await async_client.guide_groups.update(
            guide_group_key="guide_group_key",
            guide_group={
                "display_interval": {
                    "unit": "minutes",
                    "value": 30,
                },
                "display_sequence": {
                    "throttled": ["changelog-banner"],
                    "unthrottled": ["welcome-modal"],
                },
                "preview_url": "https://app.example.com/preview",
            },
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.guide_groups.with_raw_response.update(
            guide_group_key="guide_group_key",
            guide_group={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        guide_group = await response.parse()
        assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.guide_groups.with_streaming_response.update(
            guide_group_key="guide_group_key",
            guide_group={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            guide_group = await response.parse()
            assert_matches_type(GuideGroupUpdateResponse, guide_group, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `guide_group_key` but received ''"):
            await async_client.guide_groups.with_raw_response.update(
                guide_group_key="",
                guide_group={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        guide_group = await async_client.guide_groups.list()
        assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        guide_group = await async_client.guide_groups.list(
            branch="feature-branch",
            environment="development",
        )
        assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.guide_groups.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        guide_group = await response.parse()
        assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.guide_groups.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            guide_group = await response.parse()
            assert_matches_type(GuideGroupListResponse, guide_group, path=["response"])

        assert cast(Any, response.is_closed) is True
