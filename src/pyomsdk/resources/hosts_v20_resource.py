
r"""Auto-generated client for HostsV20Resource resource.
Any manual changes to this file may be overwritten when the code is regenerated.
"""
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field
from .base_resource import BaseResource
from .enums import *

class HostsV20Resource(BaseResource):
    r"""Client for HostsV20Resource resource.
    """
    
    
    class GetAllPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        project_id: str = Field(serialization_alias="PROJECT-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
        """
        
    
    
    class GetAllQueryParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        cluster_id: Optional[str] = Field(default=None, serialization_alias="clusterId")
        r"""Return only the hosts in this cluster.
        """
        
        
        envelope: Optional[bool] = Field(default=False, serialization_alias="envelope")
        r"""Flag that indicates whether or not to wrap the response in an envelope.

Some API clients cannot access the HTTP response headers or status code. To remediate this, set `envelope : true` in the query.

For endpoints that return a list of results, the `content` object is an envelope. Ops Manager adds the `status` field to the response body.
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
        
        path_params: GetAllPathParams,
        
        
        query_params: Optional[GetAllQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get All Hosts with Replication Health
### Document:
[Get All](https://www.mongodb.com/docs/ops-manager/current/reference/api/hosts-v2/get-all-hosts-in-group-v2/)
### Endpoint:
`GET /groups/{PROJECT-ID}/hosts`
### Description
Returns all hosts in the project, including the replication health of each host's replica set member.
        """
        return self._request(
            "GET",
            "/api/public/v2.0/groups/{PROJECT-ID}/hosts",
            path_params,
            query_params,
            None,
        )
    
    
    class GetByHostnameAndPortPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        hostname_port: str = Field(serialization_alias="HOSTNAME-PORT")
        r"""The host, as `hostname:port`. For example, `node1.example.com:27017`.
        """
        
        project_id: str = Field(serialization_alias="PROJECT-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
        """
        
    
    
    class GetByHostnameAndPortQueryParams(BaseModel):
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
        
    
    
    def get_by_hostname_and_port(self,
        
        path_params: GetByHostnameAndPortPathParams,
        
        
        query_params: Optional[GetByHostnameAndPortQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get One Host by Hostname and Port with Replication Health
### Document:
[Get by Hostname and Port](https://www.mongodb.com/docs/ops-manager/current/reference/api/hosts-v2/get-one-host-by-hostname-port-v2/)
### Endpoint:
`GET /groups/{PROJECT-ID}/hosts/byName/{HOSTNAME-PORT}`
### Description
Returns one host by its hostname and port, including the replication health of the host's replica set member.
        """
        return self._request(
            "GET",
            "/api/public/v2.0/groups/{PROJECT-ID}/hosts/byName/{HOSTNAME-PORT}",
            path_params,
            query_params,
            None,
        )
    
    
    class GetByIdPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        host_id: str = Field(serialization_alias="HOST-ID")
        r"""Unique identifier of the host.
        """
        
        project_id: str = Field(serialization_alias="PROJECT-ID")
        r"""Unique 24-hexadecimal digit string that identifies your project.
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
## Get One Host by ID with Replication Health
### Document:
[Get by ID](https://www.mongodb.com/docs/ops-manager/current/reference/api/hosts-v2/get-one-host-by-id-v2/)
### Endpoint:
`GET /groups/{PROJECT-ID}/hosts/{HOST-ID}`
### Description
Returns one host by its unique identifier, including the replication health of the host's replica set member.
        """
        return self._request(
            "GET",
            "/api/public/v2.0/groups/{PROJECT-ID}/hosts/{HOST-ID}",
            path_params,
            query_params,
            None,
        )
    
