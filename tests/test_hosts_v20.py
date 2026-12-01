from typing import Any

from pyomsdk.ops_manager_client import OpsManagerClient
from pyomsdk.resources.hosts_v20_resource import HostsV20Resource

# Pylint does not understand pytest fixture injection and reports false positives.
# pylint: disable=redefined-outer-name


def _project_id(project_with_cluster: dict[str, Any]) -> str:
    project_id = project_with_cluster.get("id")
    assert project_id is not None, "Project ID should not be None"
    return project_id


def _get_all_hosts(client: OpsManagerClient, project_id: str) -> list[dict[str, Any]]:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetAllPathParams(project_id=project_id)
    result = resource.get_all(path_params, None)
    assert result is not None
    return result.get("results") or []


def test_hosts_v20_get_all(client: OpsManagerClient, project_with_cluster: dict[str, Any]) -> None:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetAllPathParams(project_id=_project_id(project_with_cluster))

    result = resource.get_all(path_params, None)
    assert result is not None
    assert "error" not in result
    assert "results" in result
    assert isinstance(result["results"], list)
    assert len(result["results"]) > 0


def test_hosts_v20_get_all_filters_by_cluster(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    project_id = _project_id(project_with_cluster)
    host = _get_all_hosts(client, project_id)[0]
    cluster_id = host.get("clusterId")
    assert cluster_id is not None

    path_params = HostsV20Resource.GetAllPathParams(project_id=project_id)
    query_params = HostsV20Resource.GetAllQueryParams(cluster_id=cluster_id)
    result = resource.get_all(path_params, query_params)

    assert result is not None
    assert "error" not in result
    results = result["results"]
    assert len(results) > 0
    assert all(item.get("clusterId") == cluster_id for item in results)


def test_hosts_v20_get_all_supports_pagination(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetAllPathParams(project_id=_project_id(project_with_cluster))
    query_params = HostsV20Resource.GetAllQueryParams(items_per_page=1, page_num=1)

    result = resource.get_all(path_params, query_params)
    assert result is not None
    assert "error" not in result
    assert len(result["results"]) == 1
    assert result["totalCount"] >= 1


def test_hosts_v20_get_all_with_envelope(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetAllPathParams(project_id=_project_id(project_with_cluster))
    query_params = HostsV20Resource.GetAllQueryParams(envelope=True)

    result = resource.get_all(path_params, query_params)
    assert result is not None
    assert "error" not in result
    assert result["status"] == 200
    assert len(result["content"]["results"]) > 0


def test_hosts_v20_get_by_id(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    project_id = _project_id(project_with_cluster)
    host = _get_all_hosts(client, project_id)[0]
    host_id = host.get("id") or host.get("_id")
    assert host_id is not None

    path_params = HostsV20Resource.GetByIdPathParams(project_id=project_id, host_id=host_id)
    result = resource.get_by_id(path_params, None)

    assert result is not None
    assert "error" not in result
    assert result.get("hostname") == host.get("hostname")
    assert result.get("port") == host.get("port")


def test_hosts_v20_get_by_id_reports_unknown_host(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetByIdPathParams(
        project_id=_project_id(project_with_cluster), host_id="0" * 32
    )

    result = resource.get_by_id(path_params, None)
    assert result is not None
    assert result["error"] == 404
    assert result["errorCode"] == "HOST_NOT_FOUND"


def test_hosts_v20_get_by_hostname_and_port(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    project_id = _project_id(project_with_cluster)
    host = _get_all_hosts(client, project_id)[0]
    hostname = host.get("hostname")
    port = host.get("port")
    assert hostname is not None
    assert port is not None

    path_params = HostsV20Resource.GetByHostnameAndPortPathParams(
        project_id=project_id, hostname_port=f"{hostname}:{port}"
    )
    result = resource.get_by_hostname_and_port(path_params, None)

    assert result is not None
    assert "error" not in result
    assert (result.get("id") or result.get("_id")) == (host.get("id") or host.get("_id"))


def test_hosts_v20_get_by_hostname_and_port_accepts_query_params(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    project_id = _project_id(project_with_cluster)
    host = _get_all_hosts(client, project_id)[0]
    hostname_port = f"{host['hostname']}:{host['port']}"

    path_params = HostsV20Resource.GetByHostnameAndPortPathParams(
        project_id=project_id, hostname_port=hostname_port
    )
    result = resource.get_by_hostname_and_port(
        path_params, HostsV20Resource.GetByHostnameAndPortQueryParams(envelope=True)
    )

    assert result is not None
    assert "error" not in result
    assert result["status"] == 200
    assert (result["content"].get("id") or result["content"].get("_id")) == (
        host.get("id") or host.get("_id")
    )


def test_hosts_v20_get_by_hostname_and_port_reports_unknown_host(
    client: OpsManagerClient, project_with_cluster: dict[str, Any]
) -> None:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetByHostnameAndPortPathParams(
        project_id=_project_id(project_with_cluster), hostname_port="unknown-host:27017"
    )

    result = resource.get_by_hostname_and_port(path_params, None)
    assert result is not None
    assert result["error"] == 404
    assert result["errorCode"] == "HOSTNAME_AND_PORT_NOT_FOUND"


def test_hosts_v20_get_all_reports_unknown_project(client: OpsManagerClient) -> None:
    resource = client.hosts_v20_resource
    path_params = HostsV20Resource.GetAllPathParams(project_id="0" * 24)

    result = resource.get_all(path_params, None)
    assert result is not None
    assert result["error"] == 404
    assert result["errorCode"] == "GROUP_NOT_FOUND"
