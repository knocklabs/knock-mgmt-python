# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = [
    "WarehouseUpdateParams",
    "Warehouse",
    "WarehouseConnectionSettings",
    "WarehouseConnectionSettingsRedshiftConnectionSettingsRequest",
    "WarehouseConnectionSettingsSnowflakeConnectionSettingsRequest",
    "WarehouseConnectionSettingsPostgresConnectionSettingsRequest",
    "WarehouseConnectionSettingsBigQueryConnectionSettingsRequest",
    "WarehouseConnectionSettingsDatabricksConnectionSettingsRequest",
]


class WarehouseUpdateParams(TypedDict, total=False):
    warehouse: Required[Warehouse]
    """A warehouse payload for upsert.

    Fields left out keep their current values. `name` and `type` are required to
    create a warehouse, and `type` can't change after. A warehouse can be created
    without `connection_settings` and connected later.
    """

    environment: str
    """The environment slug. When omitted, the account's default environment is used."""


class WarehouseConnectionSettingsRedshiftConnectionSettingsRequest(TypedDict, total=False):
    """Settings for connecting to Redshift."""

    cluster_identifier: str
    """The Redshift cluster identifier."""

    database: str
    """The database to read from."""

    host: str
    """The warehouse hostname."""

    iam_role_arn: str
    """The AWS IAM role to assume."""

    port: int
    """The connection port."""

    region: str
    """The AWS region of the cluster."""

    ssh_public_key: Optional[str]
    """The public key to install on the SSH host. Knock generates one if omitted."""

    ssh_tunnel_host: Optional[str]
    """The SSH tunnel hostname."""

    ssh_tunnel_port: Optional[int]
    """The SSH tunnel port."""

    ssh_tunnel_username: Optional[str]
    """The SSH tunnel user."""

    username: str
    """The database user."""


class WarehouseConnectionSettingsSnowflakeConnectionSettingsRequest(TypedDict, total=False):
    """Settings for connecting to Snowflake."""

    database: str
    """The database to read from."""

    host: str
    """The warehouse hostname."""

    port: int
    """The connection port."""

    public_key: Optional[str]
    """The public key to install in Snowflake. Knock generates one if omitted."""

    username: str
    """The database user."""


class WarehouseConnectionSettingsPostgresConnectionSettingsRequest(TypedDict, total=False):
    """Settings for connecting to Postgres."""

    database: str
    """The database to read from."""

    host: str
    """The warehouse hostname."""

    password: str
    """The Postgres password. Send it again to change the connection."""

    port: int
    """The connection port."""

    ssh_public_key: Optional[str]
    """The public key to install on the SSH host. Knock generates one if omitted."""

    ssh_tunnel_host: Optional[str]
    """The SSH tunnel hostname."""

    ssh_tunnel_port: Optional[int]
    """The SSH tunnel port."""

    ssh_tunnel_username: Optional[str]
    """The SSH tunnel user."""

    username: str
    """The database user."""


class WarehouseConnectionSettingsBigQueryConnectionSettingsRequest(TypedDict, total=False):
    """Settings for connecting to BigQuery."""

    project_id: str
    """The Google Cloud project ID."""

    region: str
    """The BigQuery dataset location."""

    service_account_email: str
    """The Google service account email."""

    service_account_key: str
    """The entire Google service account JSON file as a string.

    Required for new connections, changes to key-based connections, and switching
    service accounts. Omit it to keep an existing role connection.
    """


class WarehouseConnectionSettingsDatabricksConnectionSettingsRequest(TypedDict, total=False):
    """Settings for connecting to Databricks."""

    catalog: str
    """The catalog to read from."""

    client_id: str
    """The service principal client ID."""

    client_secret: str
    """The Databricks client secret. Send it again to change the connection."""

    host: str
    """The warehouse hostname."""

    http_path: str
    """The SQL warehouse HTTP path."""

    port: int
    """The connection port."""


WarehouseConnectionSettings: TypeAlias = Union[
    WarehouseConnectionSettingsRedshiftConnectionSettingsRequest,
    WarehouseConnectionSettingsSnowflakeConnectionSettingsRequest,
    WarehouseConnectionSettingsPostgresConnectionSettingsRequest,
    WarehouseConnectionSettingsBigQueryConnectionSettingsRequest,
    WarehouseConnectionSettingsDatabricksConnectionSettingsRequest,
    Optional[object],
]


class Warehouse(TypedDict, total=False):
    """A warehouse payload for upsert.

    Fields left out keep their current values. `name` and `type` are required to create a warehouse, and `type` can't change after. A warehouse can be created without `connection_settings` and connected later.
    """

    connection_settings: Optional[WarehouseConnectionSettings]
    """Connection settings for the warehouse type.

    Omitted fields keep their current values.
    """

    name: str
    """The name of the warehouse."""

    type: Literal["redshift", "snowflake", "postgres", "bigquery", "databricks"]
    """The type of data warehouse."""
