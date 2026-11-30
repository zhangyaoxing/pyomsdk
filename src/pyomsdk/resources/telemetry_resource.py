
r"""Auto-generated client for TelemetryResource resource.
Any manual changes to this file may be overwritten when the code is regenerated.
"""
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field
from .base_resource import BaseResource
from .enums import *

class TelemetryResource(BaseResource):
    r"""Client for TelemetryResource resource.
    """
    
    
    
    
    def retrieve_telemetry_data(self,
        
        
        
    ) -> dict[str, Any]:
        r"""
## Retrieve Telemetry Data
### Document:
[Retrieve Telemetry Data](https://www.mongodb.com/docs/ops-manager/current/reference/api/telemetry/get-data/)
### Endpoint:
`GET /collection/details`
### Description
Retrieve telemetry collection status and configuration details for your Ops Manager installation.
        """
        return self._request(
            "GET",
            "/api/private/v1.0/telemetry/collection/details",
            None,
            None,
            None,
        )
    
    
    
    
    class ToggleTelemetryStatusBodyParams(BaseModel):
        model_config = ConfigDict(populate_by_name=True)
        
        
        enabled: bool = Field(serialization_alias="enabled")
        r"""Set to `true` to enable telemetry, or `false` to disable telemetry. Starting in Ops Manager 9.0.2 and 8.0.28, `false` turns off product usage telemetry: Ops Manager stops collecting and sending it, and `next_job` becomes `null`. Setting `false` requires an active telemetry exemption on the installed license key. To learn how to request an exemption, see [Telemetry Exemption](/docs/ops-manager/current/reference/telemetry-overview/#std-label-om-product-usage-telemetry-exemption)
        """
        
    
    def toggle_telemetry_status(self,
        
        
        
        body_params: ToggleTelemetryStatusBodyParams,
        
    ) -> dict[str, Any]:
        r"""
## Toggle Telemetry Status
### Document:
[Toggle Telemetry Status](https://www.mongodb.com/docs/ops-manager/current/reference/api/telemetry/toggle-status/)
### Endpoint:
`PATCH /collection/status`
### Description
Enable or disable telemetry collection for your Ops Manager installation.
        """
        return self._request(
            "PATCH",
            "/api/private/v1.0/telemetry/collection/status",
            None,
            None,
            body_params,
        )
    
