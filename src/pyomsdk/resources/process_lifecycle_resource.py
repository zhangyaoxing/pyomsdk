
r"""Auto-generated client for ProcessLifecycleResource resource.
Any manual changes to this file may be overwritten when the code is regenerated.
"""
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field
from .base_resource import BaseResource
from .enums import *

class ProcessLifecycleResource(BaseResource):
    r"""Client for ProcessLifecycleResource resource.
    """
    
    
    class RestartAProcessPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        group_id: str = Field(serialization_alias="GROUP-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
        """
        
        host_port: str = Field(serialization_alias="HOST-PORT")
        r"""Target process, as `hostname:port`. For example, `node1.example.com:27017`.
        """
        
    
    
    class RestartAProcessQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        dry_run: Optional[bool] = Field(default=False, serialization_alias="dryRun")
        r"""If `true`, Ops Manager validates the request and returns the changed process without publishing it or adding an activity feed event. Ops Manager rejects any value other than `true` or `false` with `400 INVALID_QUERY_PARAMETER`.
        """
        
        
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
        
    
    
    def restart_a_process(self,
        
        path_params: RestartAProcessPathParams,
        
        
        query_params: Optional[RestartAProcessQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Restart a Process with the Public API
### Document:
[Restart a Process](https://www.mongodb.com/docs/ops-manager/current/reference/api/process-lifecycle/process-lifecycle-restart/)
### Endpoint:
`POST /groups/{GROUP-ID}/process/{HOST-PORT}:restart`
### Description
Use this endpoint to gracefully restart a running process. Ops Manager sets `lastRestart` for the process in the automation configuration and publishes the change. If the process is the current primary, the Automation Agent steps it down before it restarts the process.
        """
        return self._request(
            "POST",
            "/api/public/v1.0/groups/{GROUP-ID}/process/{HOST-PORT}:restart",
            path_params,
            query_params,
            None,
        )
    
    
    class ResyncAProcessPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        group_id: str = Field(serialization_alias="GROUP-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
        """
        
        host_port: str = Field(serialization_alias="HOST-PORT")
        r"""Target process, as `hostname:port`. For example, `node1.example.com:27017`.
        """
        
    
    
    class ResyncAProcessQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        dry_run: Optional[bool] = Field(default=False, serialization_alias="dryRun")
        r"""If `true`, Ops Manager validates the request and returns the changed process without publishing it or adding an activity feed event. Ops Manager rejects any value other than `true` or `false` with `400 INVALID_QUERY_PARAMETER`.
        """
        
        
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
        
    
    
    def resync_a_process(self,
        
        path_params: ResyncAProcessPathParams,
        
        
        query_params: Optional[ResyncAProcessQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Resync a Process with the Public API
### Document:
[Resync a Process](https://www.mongodb.com/docs/ops-manager/current/reference/api/process-lifecycle/process-lifecycle-resync/)
### Endpoint:
`POST /groups/{GROUP-ID}/process/{HOST-PORT}:resync`
### Description
Use this endpoint to trigger an initial sync on a replica set member. Ops Manager sets `lastResync` for the process in the automation configuration and publishes the change. Use resync to recover a member stuck in `RECOVERING` because it fell behind the oplog window.
        """
        return self._request(
            "POST",
            "/api/public/v1.0/groups/{GROUP-ID}/process/{HOST-PORT}:resync",
            path_params,
            query_params,
            None,
        )
    
    
    class ShutDownAProcessPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        group_id: str = Field(serialization_alias="GROUP-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
        """
        
        host_port: str = Field(serialization_alias="HOST-PORT")
        r"""Target process, as `hostname:port`. For example, `node1.example.com:27017`.
        """
        
    
    
    class ShutDownAProcessQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        dry_run: Optional[bool] = Field(default=False, serialization_alias="dryRun")
        r"""If `true`, Ops Manager validates the request and returns the changed process without publishing it or adding an activity feed event. Ops Manager rejects any value other than `true` or `false` with `400 INVALID_QUERY_PARAMETER`.
        """
        
        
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
        
    
    
    def shut_down_a_process(self,
        
        path_params: ShutDownAProcessPathParams,
        
        
        query_params: Optional[ShutDownAProcessQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Shut Down a Process with the Public API
### Document:
[Shut Down a Process](https://www.mongodb.com/docs/ops-manager/current/reference/api/process-lifecycle/process-lifecycle-shutdown/)
### Endpoint:
`POST /groups/{GROUP-ID}/process/{HOST-PORT}:shutdown`
### Description
Use this endpoint to gracefully stop a running process. Ops Manager sets `disabled` to `true` for the process in the automation configuration and publishes the change. If the process is the current primary, the Automation Agent steps it down before it stops the process.
        """
        return self._request(
            "POST",
            "/api/public/v1.0/groups/{GROUP-ID}/process/{HOST-PORT}:shutdown",
            path_params,
            query_params,
            None,
        )
    
    
    class StartAProcessPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        group_id: str = Field(serialization_alias="GROUP-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
        """
        
        host_port: str = Field(serialization_alias="HOST-PORT")
        r"""Target process, as `hostname:port`. For example, `node1.example.com:27017`.
        """
        
    
    
    class StartAProcessQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        dry_run: Optional[bool] = Field(default=False, serialization_alias="dryRun")
        r"""If `true`, Ops Manager validates the request and returns the changed process without publishing it or adding an activity feed event. Ops Manager rejects any value other than `true` or `false` with `400 INVALID_QUERY_PARAMETER`.
        """
        
        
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
        
    
    
    def start_a_process(self,
        
        path_params: StartAProcessPathParams,
        
        
        query_params: Optional[StartAProcessQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Start a Process with the Public API
### Document:
[Start a Process](https://www.mongodb.com/docs/ops-manager/current/reference/api/process-lifecycle/process-lifecycle-startup/)
### Endpoint:
`POST /groups/{GROUP-ID}/process/{HOST-PORT}:startup`
### Description
Use this endpoint to start a process that was previously shut down. Ops Manager sets `disabled` to `false` for the process in the automation configuration and publishes the change.
        """
        return self._request(
            "POST",
            "/api/public/v1.0/groups/{GROUP-ID}/process/{HOST-PORT}:startup",
            path_params,
            query_params,
            None,
        )
    
