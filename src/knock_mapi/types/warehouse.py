# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "Warehouse",
    "ConnectionSettings",
    "ConnectionSettingsRedshiftConnectionSettings",
    "ConnectionSettingsSnowflakeConnectionSettings",
    "ConnectionSettingsPostgresConnectionSettings",
    "ConnectionSettingsBigQueryConnectionSettings",
    "ConnectionSettingsDatabricksConnectionSettings",
]


class ConnectionSettingsRedshiftConnectionSettings(BaseModel):
    """Saved Redshift connection settings."""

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

    username: str
    """The database user."""

    ssh_public_key: Optional[str] = None
    """The public key to install on the SSH host. Knock generates one if omitted."""

    ssh_tunnel_host: Optional[str] = None
    """The SSH tunnel hostname."""

    ssh_tunnel_port: Optional[int] = None
    """The SSH tunnel port."""

    ssh_tunnel_username: Optional[str] = None
    """The SSH tunnel user."""


class ConnectionSettingsSnowflakeConnectionSettings(BaseModel):
    """Saved Snowflake connection settings."""

    database: str
    """The database to read from."""

    host: str
    """The warehouse hostname."""

    port: int
    """The connection port."""

    username: str
    """The database user."""

    public_key: Optional[str] = None
    """The public key to install in Snowflake. Knock generates one if omitted."""


class ConnectionSettingsPostgresConnectionSettings(BaseModel):
    """Saved Postgres connection settings."""

    database: str
    """The database to read from."""

    host: str
    """The warehouse hostname."""

    password_set: bool
    """Whether the Postgres password is set."""

    port: int
    """The connection port."""

    username: str
    """The database user."""

    ssh_public_key: Optional[str] = None
    """The public key to install on the SSH host. Knock generates one if omitted."""

    ssh_tunnel_host: Optional[str] = None
    """The SSH tunnel hostname."""

    ssh_tunnel_port: Optional[int] = None
    """The SSH tunnel port."""

    ssh_tunnel_username: Optional[str] = None
    """The SSH tunnel user."""


class ConnectionSettingsBigQueryConnectionSettings(BaseModel):
    """Saved BigQuery connection settings."""

    project_id: str
    """The Google Cloud project ID."""

    region: str
    """The BigQuery dataset location."""

    service_account_email: str
    """The Google service account email."""

    service_account_key_set: bool
    """Whether a service account JSON key has been set."""


class ConnectionSettingsDatabricksConnectionSettings(BaseModel):
    """Saved Databricks connection settings."""

    catalog: str
    """The catalog to read from."""

    client_id: str
    """The service principal client ID."""

    client_secret_set: bool
    """Whether the Databricks client secret is set."""

    host: str
    """The warehouse hostname."""

    http_path: str
    """The SQL warehouse HTTP path."""

    port: int
    """The connection port."""


ConnectionSettings: TypeAlias = Union[
    ConnectionSettingsRedshiftConnectionSettings,
    ConnectionSettingsSnowflakeConnectionSettings,
    ConnectionSettingsPostgresConnectionSettings,
    ConnectionSettingsBigQueryConnectionSettings,
    ConnectionSettingsDatabricksConnectionSettings,
    Optional[object],
    None,
]


class Warehouse(BaseModel):
    """A warehouse is one database in your data warehouse that Knock reads from.

    Warehouses belong to the project and are shared by every environment.
    """

    connection_status: Literal["not_configured", "key_not_installed", "failed", "connecting", "untested", "connected"]
    """The status of the warehouse's connection."""

    created_at: datetime
    """When the warehouse was created."""

    key: str
    """The unique key of the warehouse."""

    name: str
    """The name of the warehouse."""

    type: Literal["redshift", "snowflake", "postgres", "bigquery", "databricks"]
    """The type of data warehouse."""

    updated_at: datetime
    """When the warehouse was last updated."""

    connection_error: Optional[Dict[str, object]] = None
    """The error from the last connection test, with a `code` and a `message`.

    Null when the last test passed.
    """

    connection_settings: Optional[ConnectionSettings] = None
    """The saved connection settings for the warehouse type.

    Secrets are never returned.
    """

    last_tested_at: Optional[datetime] = None
    """When the connection was last tested."""
