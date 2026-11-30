
r"""Auto-generated client for LicenseKeysResource resource.
Any manual changes to this file may be overwritten when the code is regenerated.
"""
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field
from .base_resource import BaseResource
from .enums import *

class LicenseKeysResource(BaseResource):
    r"""Client for LicenseKeysResource resource.
    """
    
    
    
    class GetKeyManagerIdQueryParams(BaseModel):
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
        
    
    
    def get_key_manager_id(self,
        
        
        query_params: Optional[GetKeyManagerIdQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get the Key Manager ID of an Installation
### Document:
[Get Key Manager ID](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/get-key-manager-id/)
### Endpoint:
`GET /admin/artifacts/identity`
### Description
Retrieves the Key Manager ID of an Ops Manager installation. The Key Manager ID identifies the installation, including every instance in a high-availability setup. The Key Portal uses it to issue a license key for your installation. Ops Manager returns it in the `holderId` field and rejects a license key that MongoDB issued for a different Key Manager ID.
        """
        return self._request(
            "GET",
            "/api/public/v1.0/admin/artifacts/identity",
            None,
            query_params,
            None,
        )
    
    
    class GetReleaseReceiptPathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        artifact_id: str = Field(serialization_alias="artifactId")
        r"""Unique identifier of the released license key.
        """
        
    
    
    class GetReleaseReceiptQueryParams(BaseModel):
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
        
    
    
    def get_release_receipt(self,
        
        path_params: GetReleaseReceiptPathParams,
        
        
        query_params: Optional[GetReleaseReceiptQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get the Release Receipt for a License Key
### Document:
[Get Release Receipt](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/get-license-key-release-receipt/)
### Endpoint:
`GET /admin/artifacts/{artifactId}/receipt`
### Description
Retrieves a signed receipt that confirms you released a license key from an Ops Manager installation. Ops Manager returns a receipt only for a released license key. The Ops Manager interface offers the same receipt as a download.
        """
        return self._request(
            "GET",
            "/api/public/v1.0/admin/artifacts/{artifactId}/receipt",
            path_params,
            query_params,
            None,
        )
    
    
    
    class GetStatusQueryParams(BaseModel):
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
        
    
    
    def get_status(self,
        
        
        query_params: Optional[GetStatusQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Get the License Key Status of an Installation
### Document:
[Get Status](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/get-license-key-status/)
### Endpoint:
`GET /admin/licenses`
### Description
Retrieves the current license key status, the installed license keys, and the active entitlements of an Ops Manager installation. Ops Manager reads the current status instead of a cached value.
        """
        return self._request(
            "GET",
            "/api/public/v1.0/admin/licenses",
            None,
            query_params,
            None,
        )
    
    
    
    class InstallQueryParams(BaseModel):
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
        
    
    
    def install(self,
        
        
        query_params: Optional[InstallQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Install a License Key in Ops Manager
### Document:
[Install](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/install-license-key/)
### Endpoint:
`PUT /admin/licenses`
### Description
Installs a signed license key file in an Ops Manager installation to add coverage after you generate a license key in the Key Portal. If Ops Manager accepts the license key, it recalculates the license key status and returns it, and records a `License installed` audit event.
        """
        return self._request(
            "PUT",
            "/api/public/v1.0/admin/licenses",
            None,
            query_params,
            None,
        )
    
    
    
    class RecomputeStatusQueryParams(BaseModel):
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
        
    
    
    def recompute_status(self,
        
        
        query_params: Optional[RecomputeStatusQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Recompute the License Key Status on Demand
### Document:
[Recompute Status](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/recompute-license-key-status/)
### Endpoint:
`POST /admin/licenses/recompute`
### Description
Ops Manager calculates the license key status every hour and after you install or release a license key. Use this endpoint to recalculate the status on demand instead of waiting for the next scheduled calculation, for example after you fix a verification issue outside the API.
        """
        return self._request(
            "POST",
            "/api/public/v1.0/admin/licenses/recompute",
            None,
            query_params,
            None,
        )
    
    
    class ReleasePathParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        artifact_id: str = Field(serialization_alias="artifactId")
        r"""Unique identifier of the license key to release. Retrieve this value from the `licenses[n].artifactId` field of the [Get the License Key Status of an Installation](/docs/ops-manager/current/reference/api/admin/license-keys/get-license-key-status/#std-label-om-api-get-license-key-status) response.
        """
        
    
    
    class ReleaseQueryParams(BaseModel):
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
        
    
    
    def release(self,
        
        path_params: ReleasePathParams,
        
        
        query_params: Optional[ReleaseQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Release a License Key from Ops Manager
### Document:
[Release](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/release-license-key/)
### Endpoint:
`DELETE /admin/licenses/{artifactId}`
### Description
Releases a license key from an Ops Manager installation. Use this endpoint when the installation no longer needs the license key. Ops Manager recalculates the license key status and returns it. Ops Manager records a `License released` audit event.
        """
        return self._request(
            "DELETE",
            "/api/public/v1.0/admin/licenses/{artifactId}",
            path_params,
            query_params,
            None,
        )
    
    
    
    class RotateIdentityKeyQueryParams(BaseModel):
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
        
    
    
    def rotate_identity_key(self,
        
        
        query_params: Optional[RotateIdentityKeyQueryParams],
        
        
    ) -> dict[str, Any]:
        r"""
## Rotate the Identity Key of an Installation
### Document:
[Rotate Identity Key](https://www.mongodb.com/docs/ops-manager/current/reference/api/admin/license-keys/rotate-identity-key/)
### Endpoint:
`POST /admin/artifacts/identity/rotate`
### Description
Your Ops Manager installation generates an identity key: a key pair that the installation uses to prove its identity when it connects to MongoDB. If someone outside your organization obtains the private key, the key is compromised, and they could impersonate your installation.
        """
        return self._request(
            "POST",
            "/api/public/v1.0/admin/artifacts/identity/rotate",
            None,
            query_params,
            None,
        )
    
