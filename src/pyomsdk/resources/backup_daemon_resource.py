
r"""Auto-generated client for BackupDaemonResource resource.
Any manual changes to this file may be overwritten when the code is regenerated.
"""
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field
from .base_resource import BaseResource
from .enums import *

class BackupDaemonResource(BaseResource):
    r"""Client for BackupDaemonResource resource.
    """
    
    
    class CreatePathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        machine: str = Field(serialization_alias="MACHINE")
        r"""Hostname or IP address of the machine that serves the Backup Daemon.
        """
        
    
    
    class CreateQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        envelope: Optional[bool] = Field(default=False, serialization_alias="envelope")
        r"""Flag that indicates whether to wrap the response in an envelope.

Some API clients cannot access the HTTP response headers or status code. To remediate this, set **envelope=true** in the query.

For endpoints that return one result, the response body includes:

- `status`: HTTP response code
- `content`: Expected response body
        """
        
        
        pretty: Optional[bool] = Field(default=False, serialization_alias="pretty")
        r"""Flag indicating whether the response body is in a [prettyprint](https://en.wikipedia.org/wiki/Pretty-printing) format.
        """
        
    
    
    class CreateBodyParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        assignment_enabled: Optional[bool] = Field(default=None, serialization_alias="assignmentEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) can be assigned backup jobs.
        """
        
        
        backup_jobs_enabled: Optional[bool] = Field(default=None, serialization_alias="backupJobsEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) can be used to backup databases.
        """
        
        
        configured: Optional[bool] = Field(default=None, serialization_alias="configured")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) is ready to use.
        """
        
        
        garbage_collection_enabled: Optional[bool] = Field(default=None, serialization_alias="garbageCollectionEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) has garbage collection set.
        """
        
        
        head_disk_type: Optional[HeadDiskType] = Field(default=None, serialization_alias="headDiskType")
        r"""Type of disk used to store the [head directory.](/docs/ops-manager/current/reference/glossary/#std-term-head-directory)

The accepted values for this option are:

- `HDD`
- `SSD`
        """
        
        
        labels: Optional[list[str]] = Field(default=None, serialization_alias="labels")
        r"""Array of tags to manage which [backup jobs](/docs/ops-manager/current/reference/glossary/#std-term-backup-job) Ops Manager can assign to which [Backup Daemons.](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-Backup-Daemon)

Setting these tags limits which backup jobs this Backup Daemon can process. If omitted, this Backup Daemon can only process backup jobs for projects that do not use labels to filter their jobs.
        """
        
        
        class MachineParams(BaseModel):
            model_config = ConfigDict(populate_by_name=True)
            
            head_root_directory: Optional[str] = Field(default=None, serialization_alias="headRootDirectory")
            r"""Root-relative path of the [head directory](/docs/ops-manager/current/reference/glossary/#std-term-head-directory) on this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host. Accepts paths with or without a trailing slash. Ops Manager normalizes the path to the canonical form, with exactly one trailing slash, and always stores and returns that form. Multiple trailing slashes collapse to one. For example, if you submit `/data` or `/data//`, Ops Manager stores and returns `/data/`. Lookups accept any spelling and match the canonical form.
            """
            
            machine: str = Field(serialization_alias="machine")
            r"""Hostname or IP address of the [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host.
            """
            
        
        machine: MachineParams = Field(serialization_alias="machine")
        r"""[Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host and its [head directories.](/docs/ops-manager/current/reference/glossary/#std-term-head-directory)
        """
        
        
        num_workers: Optional[int] = Field(default=None, serialization_alias="numWorkers")
        r"""Number of worker processes that can perform tasks (that is, backup, restore, or groom) for the [Backup Daemon.](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon)
        """
        
        
        resource_usage_enabled: Optional[bool] = Field(default=None, serialization_alias="resourceUsageEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) has its resource usage monitored.
        """
        
        
        restore_queryable_jobs_enabled: Optional[bool] = Field(default=None, serialization_alias="restoreQueryableJobsEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) can perform [queryable restores.](/docs/ops-manager/current/tutorial/query-backup/#std-label-om-query-backup)
        """
        
    
    def create(self,
        
        path_params: CreatePathParams,
        
        
        query_params: Optional[CreateQueryParams],
        
        
        body_params: CreateBodyParams,
        
    ) -> dict[str, Any]:
        r"""
## Create One Backup Daemon Configuration
### Document:
[Create](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/backup/daemonconfigs/create-one-backup-daemon-configuration/)
### Endpoint:
`PUT /daemon/configs/{MACHINE}`
### Description
Configures a new [Backup Daemon.](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon)
        """
        return self._request(
            "PUT",
            "/api/public/v1.0/admin/backup/daemon/configs/{MACHINE}",
            path_params,
            query_params,
            body_params,
        )
    
    
    class DeletePathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        head_root_directory: str = Field(serialization_alias="HEAD-ROOT-DIRECTORY")
        r"""Root-relative [URL-encoded path](https://en.wikipedia.org/wiki/Percent-encoding?oldid=810929127) of the [head directory](/docs/ops-manager/current/reference/glossary/#std-term-head-directory) on this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host. May be omitted if the Backup Daemon has not been configured.
        """
        
        machine: str = Field(serialization_alias="MACHINE")
        r"""Hostname or IP address of the machine that serves the Backup Daemon.
        """
        
    
    
    class DeleteQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        envelope: Optional[bool] = Field(default=False, serialization_alias="envelope")
        r"""Flag that indicates whether to wrap the response in an envelope.

Some API clients cannot access the HTTP response headers or status code. To remediate this, set **envelope=true** in the query.

For endpoints that return one result, the response body includes:

- `status`: HTTP response code
- `content`: Expected response body
        """
        
        
        pretty: Optional[bool] = Field(default=False, serialization_alias="pretty")
        r"""Flag indicating whether the response body is in a [prettyprint](https://en.wikipedia.org/wiki/Pretty-printing) format.
        """
        
    
    
    def delete(self,
        
        path_params: DeletePathParams,
        
        
        query_params: Optional[DeleteQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Delete One Backup Daemon Configuration
### Document:
[Delete](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/backup/daemonconfigs/delete-one-backup-daemon-configuration/)
### Endpoint:
`DELETE /daemon/configs/{MACHINE}/{HEAD-ROOT-DIRECTORY}`
### Description
Deletes the configuration of one backup daemon.
        """
        return self._request(
            "DELETE",
            "/api/public/v1.0/admin/backup/daemon/configs/{MACHINE}/{HEAD-ROOT-DIRECTORY}",
            path_params,
            query_params,
            None,
        )
    
    
    
    class GetAllQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        backup_jobs_enabled_only: Optional[bool] = Field(default=True, serialization_alias="backupJobsEnabledOnly")
        r"""Flag indicating whether to exclude daemons not enabled for backing up databases from the response. Set this to `false` to include daemon configurations with the `backupJobsEnabled` flag set to `false`.
        """
        
        
        envelope: Optional[bool] = Field(default=False, serialization_alias="envelope")
        r"""Flag that indicates whether or not to wrap the response in an envelope.

Some API clients cannot access the HTTP response headers or status code. To remediate this, set `envelope : true` in the query.

For endpoints that return a list of results, the `results` object is an envelope. Ops Manager adds the `status` field to the response body.
        """
        
        
        items_per_page: Optional[int] = Field(default=100, serialization_alias="itemsPerPage")
        r"""Number of items to return per page, up to a maximum of 500.
        """
        
        
        page_num: Optional[int] = Field(default=1, serialization_alias="pageNum")
        r"""One-based integer that returns a subsection of results.
        """
        
        
        pretty: Optional[bool] = Field(default=False, serialization_alias="pretty")
        r"""Flag that indicates whether the response body should be in a [prettyprint](https://en.wikipedia.org/wiki/Pretty-printing) format.
        """
        
    
    
    def get_all(self,
        
        
        query_params: Optional[GetAllQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get All Backup Daemon Configurations
### Document:
[Get All](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/backup/daemonconfigs/get-all-backup-daemon-configurations/)
### Endpoint:
`GET /daemon/configs`
### Description
Retrieves the configurations of all backup daemons.
        """
        return self._request(
            "GET",
            "/api/public/v1.0/admin/backup/daemon/configs",
            None,
            query_params,
            None,
        )
    
    
    class GetByIdPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        head_root_directory: str = Field(serialization_alias="HEAD-ROOT-DIRECTORY")
        r"""Root-relative [URL-encoded path](https://en.wikipedia.org/wiki/Percent-encoding?oldid=810929127) of the [head directory](/docs/ops-manager/current/reference/glossary/#std-term-head-directory) on this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host. May be omitted if the Backup Daemon has not been configured.
        """
        
        machine: str = Field(serialization_alias="MACHINE")
        r"""Hostname or IP address of the machine that serves the Backup Daemon.
        """
        
    
    
    class GetByIdQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        envelope: Optional[bool] = Field(default=False, serialization_alias="envelope")
        r"""Flag that indicates whether to wrap the response in an envelope.

Some API clients cannot access the HTTP response headers or status code. To remediate this, set **envelope=true** in the query.

For endpoints that return one result, the response body includes:

- `status`: HTTP response code
- `content`: Expected response body
        """
        
        
        pretty: Optional[bool] = Field(default=False, serialization_alias="pretty")
        r"""Flag indicating whether the response body is in a [prettyprint](https://en.wikipedia.org/wiki/Pretty-printing) format.
        """
        
    
    
    def get_by_id(self,
        
        path_params: GetByIdPathParams,
        
        
        query_params: Optional[GetByIdQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get One Backup Daemon Configuration by ID
### Document:
[Get by ID](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/backup/daemonconfigs/get-one-backup-daemon-configuration-by-host/)
### Endpoint:
`GET /daemon/configs/{MACHINE}/{HEAD-ROOT-DIRECTORY}`
### Description
Retrieves the configuration of one backup daemon.
        """
        return self._request(
            "GET",
            "/api/public/v1.0/admin/backup/daemon/configs/{MACHINE}/{HEAD-ROOT-DIRECTORY}",
            path_params,
            query_params,
            None,
        )
    
    
    class UpdatePathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        head_root_directory: str = Field(serialization_alias="HEAD-ROOT-DIRECTORY")
        r"""Root-relative [URL-encoded path](https://en.wikipedia.org/wiki/Percent-encoding?oldid=810929127) of the [head directory](/docs/ops-manager/current/reference/glossary/#std-term-head-directory) on this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host.

Requests encode slashes in the URL path. For example, for Linux platforms, you should add the head directory in this format:

```
http://localhost:8080/api/public/v1.0/admin/backup/daemon/config/localhost/%2Fdata%2Fbackup%2F
```
        """
        
        machine: str = Field(serialization_alias="MACHINE")
        r"""Hostname or IP address of the machine that serves the Backup Daemon.
        """
        
    
    
    class UpdateQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        envelope: Optional[bool] = Field(default=False, serialization_alias="envelope")
        r"""Flag that indicates whether to wrap the response in an envelope.

Some API clients cannot access the HTTP response headers or status code. To remediate this, set **envelope=true** in the query.

For endpoints that return one result, the response body includes:

- `status`: HTTP response code
- `content`: Expected response body
        """
        
        
        pretty: Optional[bool] = Field(default=False, serialization_alias="pretty")
        r"""Flag indicating whether the response body is in a [prettyprint](https://en.wikipedia.org/wiki/Pretty-printing) format.
        """
        
    
    
    class UpdateBodyParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        assignment_enabled: Optional[bool] = Field(default=None, serialization_alias="assignmentEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) can be assigned backup jobs.
        """
        
        
        backup_jobs_enabled: Optional[bool] = Field(default=None, serialization_alias="backupJobsEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) can be used to backup databases.
        """
        
        
        configured: Optional[bool] = Field(default=None, serialization_alias="configured")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) is ready to use.
        """
        
        
        garbage_collection_enabled: Optional[bool] = Field(default=None, serialization_alias="garbageCollectionEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) has garbage collection set.
        """
        
        
        head_disk_type: Optional[HeadDiskType] = Field(default=None, serialization_alias="headDiskType")
        r"""Type of disk used to store the [head directory.](/docs/ops-manager/current/reference/glossary/#std-term-head-directory)

The accepted values for this option are:

- `HDD`
- `SSD`
        """
        
        
        labels: Optional[list[str]] = Field(default=None, serialization_alias="labels")
        r"""Array of tags to manage which [backup jobs](/docs/ops-manager/current/reference/glossary/#std-term-backup-job) Ops Manager can assign to which [Backup Daemons.](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-Backup-Daemon)

Setting these tags limits which backup jobs this Backup Daemon can process. If omitted, this Backup Daemon can only process backup jobs for projects that do not use labels to filter their jobs.
        """
        
        
        class MachineParams(BaseModel):
            model_config = ConfigDict(populate_by_name=True)
            
            head_root_directory: Optional[str] = Field(default=None, serialization_alias="headRootDirectory")
            r"""Root-relative path of the [head directory](/docs/ops-manager/current/reference/glossary/#std-term-head-directory) on this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host. Accepts paths with or without a trailing slash. Ops Manager normalizes the path to the canonical form, with exactly one trailing slash, and always stores and returns that form. Multiple trailing slashes collapse to one. For example, if you submit `/data` or `/data//`, Ops Manager stores and returns `/data/`. Lookups accept any spelling and match the canonical form.
            """
            
            machine: str = Field(serialization_alias="machine")
            r"""Hostname or IP address of the [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host.
            """
            
        
        machine: MachineParams = Field(serialization_alias="machine")
        r"""[Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) host and its [head directories.](/docs/ops-manager/current/reference/glossary/#std-term-head-directory)
        """
        
        
        num_workers: Optional[int] = Field(default=None, serialization_alias="numWorkers")
        r"""Number of worker processes that can perform tasks (that is, backup, restore, or groom) for the [Backup Daemon.](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon)
        """
        
        
        resource_usage_enabled: Optional[bool] = Field(default=None, serialization_alias="resourceUsageEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) has its resource usage monitored.
        """
        
        
        restore_queryable_jobs_enabled: Optional[bool] = Field(default=None, serialization_alias="restoreQueryableJobsEnabled")
        r"""Flag indicating whether this [Backup Daemon](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon) can perform [queryable restores.](/docs/ops-manager/current/tutorial/query-backup/#std-label-om-query-backup)
        """
        
    
    def update(self,
        
        path_params: UpdatePathParams,
        
        
        query_params: Optional[UpdateQueryParams],
        
        
        body_params: UpdateBodyParams,
        
    ) -> dict[str, Any]:
        r"""
## Update One Backup Daemon Configuration
### Document:
[Update](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/backup/daemonconfigs/update-one-backup-daemon-configuration/)
### Endpoint:
`PUT /daemon/configs/{MACHINE}/{HEAD-ROOT-DIRECTORY}`
### Description
Updates the configuration of one [Backup Daemon.](https://www.mongodb.com/docs/ops-manager/current/reference/glossary/#std-term-backup-daemon)
        """
        return self._request(
            "PUT",
            "/api/public/v1.0/admin/backup/daemon/configs/{MACHINE}/{HEAD-ROOT-DIRECTORY}",
            path_params,
            query_params,
            body_params,
        )
    
