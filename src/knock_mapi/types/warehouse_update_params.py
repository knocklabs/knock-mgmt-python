# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, TypedDict

__all__ = ["WarehouseUpdateParams", "Warehouse"]


class WarehouseUpdateParams(TypedDict, total=False):
    warehouse: Required[Warehouse]
    """A warehouse payload for upsert.

    Fields left out keep their current values. `name` and `type` are required to
    create a warehouse, and `type` can't change after. A warehouse can be created
    without `connection_settings` and connected later.
    """

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""


class Warehouse(TypedDict, total=False):
    """A warehouse payload for upsert.

    Fields left out keep their current values. `name` and `type` are required to create a warehouse, and `type` can't change after. A warehouse can be created without `connection_settings` and connected later.
    """

    connection_settings: Dict[str, object]
    """How Knock connects to the warehouse.

    The fields depend on the type. Redshift: `host`, `port`, `database`, `username`,
    `cluster_identifier`, `region`, and `iam_role_arn`, with optional
    `ssh_tunnel_host`, `ssh_tunnel_port`, `ssh_tunnel_username`, and
    `ssh_public_key`. Snowflake: `host`, `port`, `database`, `username`, and an
    optional `public_key`. Postgres: `host`, `port`, `database`, `username`, and
    `password`, with the same optional SSH tunnel fields as Redshift. BigQuery:
    `project_id`, `region`, and `service_account_email`. Databricks: `host`, `port`,
    `http_path`, `catalog`, `client_id`, and `client_secret`. Left out, Knock
    generates the Snowflake `public_key`, or the `ssh_public_key` for an SSH tunnel,
    and returns it for you to install. The `password` and `client_secret` are
    write-only, and needed again with any change to the connection. Fields left out
    keep their current values.
    """

    name: str
    """The name of the warehouse."""

    type: Literal["redshift", "snowflake", "postgres", "bigquery", "databricks"]
    """The type of data warehouse."""
