# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from knock_mapi import KnockMgmt, AsyncKnockMgmt
from tests.utils import assert_matches_type
from knock_mapi.types import (
    Channel,
    ChannelUpdateResponse,
    ChannelValidateResponse,
    ChannelAnalyticsResponse,
)
from knock_mapi._utils import parse_datetime
from knock_mapi.pagination import SyncEntriesCursor, AsyncEntriesCursor

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestChannels:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: KnockMgmt) -> None:
        channel = client.channels.retrieve(
            "channel_key",
        )
        assert_matches_type(Channel, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: KnockMgmt) -> None:
        response = client.channels.with_raw_response.retrieve(
            "channel_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = response.parse()
        assert_matches_type(Channel, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: KnockMgmt) -> None:
        with client.channels.with_streaming_response.retrieve(
            "channel_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = response.parse()
            assert_matches_type(Channel, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            client.channels.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: KnockMgmt) -> None:
        channel = client.channels.update(
            channel_key="channel_key",
            channel={},
        )
        assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: KnockMgmt) -> None:
        channel = client.channels.update(
            channel_key="channel_key",
            channel={
                "description": "Receipts and password resets",
                "environment_settings": {
                    "development": {
                        "channel_settings": {
                            "from_address": "bar",
                            "from_name": "bar",
                        },
                        "conditions": {
                            "all": [
                                {
                                    "operator": "equal_to",
                                    "variable": "recipient.email_opt_in",
                                    "argument": "true",
                                }
                            ]
                        },
                        "is_sandbox": True,
                        "provider_settings": {"foo": "bar"},
                    }
                },
                "name": "Transactional email",
                "provider": "email_sendgrid",
                "visible_in": ["workflow", "broadcast"],
            },
        )
        assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: KnockMgmt) -> None:
        response = client.channels.with_raw_response.update(
            channel_key="channel_key",
            channel={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = response.parse()
        assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: KnockMgmt) -> None:
        with client.channels.with_streaming_response.update(
            channel_key="channel_key",
            channel={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = response.parse()
            assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            client.channels.with_raw_response.update(
                channel_key="",
                channel={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: KnockMgmt) -> None:
        channel = client.channels.list()
        assert_matches_type(SyncEntriesCursor[Channel], channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: KnockMgmt) -> None:
        channel = client.channels.list(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            after="after",
            before="before",
            include=["environment_settings"],
            limit=0,
        )
        assert_matches_type(SyncEntriesCursor[Channel], channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: KnockMgmt) -> None:
        response = client.channels.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = response.parse()
        assert_matches_type(SyncEntriesCursor[Channel], channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: KnockMgmt) -> None:
        with client.channels.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = response.parse()
            assert_matches_type(SyncEntriesCursor[Channel], channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: KnockMgmt) -> None:
        channel = client.channels.delete(
            "channel_key",
        )
        assert channel is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: KnockMgmt) -> None:
        response = client.channels.with_raw_response.delete(
            "channel_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = response.parse()
        assert channel is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: KnockMgmt) -> None:
        with client.channels.with_streaming_response.delete(
            "channel_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = response.parse()
            assert channel is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            client.channels.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_analytics(self, client: KnockMgmt) -> None:
        channel = client.channels.analytics(
            channel_key="channel_key",
        )
        assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_analytics_with_all_params(self, client: KnockMgmt) -> None:
        channel = client.channels.analytics(
            channel_key="channel_key",
            branch="feature-branch",
            ending_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            environment="development",
            starting_at=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_analytics(self, client: KnockMgmt) -> None:
        response = client.channels.with_raw_response.analytics(
            channel_key="channel_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = response.parse()
        assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_analytics(self, client: KnockMgmt) -> None:
        with client.channels.with_streaming_response.analytics(
            channel_key="channel_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = response.parse()
            assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_analytics(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            client.channels.with_raw_response.analytics(
                channel_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate(self, client: KnockMgmt) -> None:
        channel = client.channels.validate(
            channel_key="channel_key",
            channel={},
        )
        assert_matches_type(ChannelValidateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_with_all_params(self, client: KnockMgmt) -> None:
        channel = client.channels.validate(
            channel_key="channel_key",
            channel={
                "description": "Receipts and password resets",
                "environment_settings": {
                    "development": {
                        "channel_settings": {
                            "from_address": "bar",
                            "from_name": "bar",
                        },
                        "conditions": {
                            "all": [
                                {
                                    "operator": "equal_to",
                                    "variable": "recipient.email_opt_in",
                                    "argument": "true",
                                }
                            ]
                        },
                        "is_sandbox": True,
                        "provider_settings": {"foo": "bar"},
                    }
                },
                "name": "Transactional email",
                "provider": "email_sendgrid",
                "visible_in": ["workflow", "broadcast"],
            },
        )
        assert_matches_type(ChannelValidateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate(self, client: KnockMgmt) -> None:
        response = client.channels.with_raw_response.validate(
            channel_key="channel_key",
            channel={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = response.parse()
        assert_matches_type(ChannelValidateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate(self, client: KnockMgmt) -> None:
        with client.channels.with_streaming_response.validate(
            channel_key="channel_key",
            channel={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = response.parse()
            assert_matches_type(ChannelValidateResponse, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_validate(self, client: KnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            client.channels.with_raw_response.validate(
                channel_key="",
                channel={},
            )


class TestAsyncChannels:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.retrieve(
            "channel_key",
        )
        assert_matches_type(Channel, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.channels.with_raw_response.retrieve(
            "channel_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = await response.parse()
        assert_matches_type(Channel, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.channels.with_streaming_response.retrieve(
            "channel_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = await response.parse()
            assert_matches_type(Channel, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            await async_client.channels.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.update(
            channel_key="channel_key",
            channel={},
        )
        assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.update(
            channel_key="channel_key",
            channel={
                "description": "Receipts and password resets",
                "environment_settings": {
                    "development": {
                        "channel_settings": {
                            "from_address": "bar",
                            "from_name": "bar",
                        },
                        "conditions": {
                            "all": [
                                {
                                    "operator": "equal_to",
                                    "variable": "recipient.email_opt_in",
                                    "argument": "true",
                                }
                            ]
                        },
                        "is_sandbox": True,
                        "provider_settings": {"foo": "bar"},
                    }
                },
                "name": "Transactional email",
                "provider": "email_sendgrid",
                "visible_in": ["workflow", "broadcast"],
            },
        )
        assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.channels.with_raw_response.update(
            channel_key="channel_key",
            channel={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = await response.parse()
        assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.channels.with_streaming_response.update(
            channel_key="channel_key",
            channel={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = await response.parse()
            assert_matches_type(ChannelUpdateResponse, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            await async_client.channels.with_raw_response.update(
                channel_key="",
                channel={},
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.list()
        assert_matches_type(AsyncEntriesCursor[Channel], channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.list(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            after="after",
            before="before",
            include=["environment_settings"],
            limit=0,
        )
        assert_matches_type(AsyncEntriesCursor[Channel], channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.channels.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = await response.parse()
        assert_matches_type(AsyncEntriesCursor[Channel], channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.channels.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = await response.parse()
            assert_matches_type(AsyncEntriesCursor[Channel], channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.delete(
            "channel_key",
        )
        assert channel is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.channels.with_raw_response.delete(
            "channel_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = await response.parse()
        assert channel is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.channels.with_streaming_response.delete(
            "channel_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = await response.parse()
            assert channel is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            await async_client.channels.with_raw_response.delete(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_analytics(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.analytics(
            channel_key="channel_key",
        )
        assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_analytics_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.analytics(
            channel_key="channel_key",
            branch="feature-branch",
            ending_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            environment="development",
            starting_at=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_analytics(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.channels.with_raw_response.analytics(
            channel_key="channel_key",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = await response.parse()
        assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_analytics(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.channels.with_streaming_response.analytics(
            channel_key="channel_key",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = await response.parse()
            assert_matches_type(ChannelAnalyticsResponse, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_analytics(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            await async_client.channels.with_raw_response.analytics(
                channel_key="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.validate(
            channel_key="channel_key",
            channel={},
        )
        assert_matches_type(ChannelValidateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_with_all_params(self, async_client: AsyncKnockMgmt) -> None:
        channel = await async_client.channels.validate(
            channel_key="channel_key",
            channel={
                "description": "Receipts and password resets",
                "environment_settings": {
                    "development": {
                        "channel_settings": {
                            "from_address": "bar",
                            "from_name": "bar",
                        },
                        "conditions": {
                            "all": [
                                {
                                    "operator": "equal_to",
                                    "variable": "recipient.email_opt_in",
                                    "argument": "true",
                                }
                            ]
                        },
                        "is_sandbox": True,
                        "provider_settings": {"foo": "bar"},
                    }
                },
                "name": "Transactional email",
                "provider": "email_sendgrid",
                "visible_in": ["workflow", "broadcast"],
            },
        )
        assert_matches_type(ChannelValidateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        response = await async_client.channels.with_raw_response.validate(
            channel_key="channel_key",
            channel={},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        channel = await response.parse()
        assert_matches_type(ChannelValidateResponse, channel, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate(self, async_client: AsyncKnockMgmt) -> None:
        async with async_client.channels.with_streaming_response.validate(
            channel_key="channel_key",
            channel={},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            channel = await response.parse()
            assert_matches_type(ChannelValidateResponse, channel, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_validate(self, async_client: AsyncKnockMgmt) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `channel_key` but received ''"):
            await async_client.channels.with_raw_response.validate(
                channel_key="",
                channel={},
            )
