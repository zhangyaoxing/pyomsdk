from typing import Any

import pytest

from pyomsdk.ops_manager_client import OpsManagerClient
from pyomsdk.resources.hosts_resource import HostsResource
from pyomsdk.resources.process_lifecycle_resource import ProcessLifecycleResource

# Pylint does not understand pytest fixture injection and reports false positives.
# pylint: disable=redefined-outer-name


def _project_id(project_with_cluster: dict[str, Any]) -> str:
    project_id = project_with_cluster.get("id")
    assert project_id is not None, "Project ID should not be None"
    return project_id


def _target_process(client: OpsManagerClient, project_id: str, cluster_id: str) -> tuple[str, str]:
    """Return ``(hostname:port, hostname)`` of a process that belongs to the cluster."""
    hosts_resource = client.hosts_resource
    path_params = HostsResource.GetAllPathParams(project_id=project_id)
    query_params = HostsResource.GetAllQueryParams(cluster_id=cluster_id)
    result = hosts_resource.get_all(path_params, query_params)
    hosts = (result or {}).get("results") or []
    if not hosts:
        pytest.skip(f"No hosts found in project '{project_id}', skipping test.")

    hostname = hosts[0].get("hostname")
    port = hosts[0].get("port")
    assert hostname is not None
    assert port is not None
    return f"{hostname}:{port}", hostname


def _assert_returns_process(result: dict[str, Any], hostname: str) -> None:
    """A dry run returns the changed process without publishing it."""
    assert result is not None
    assert "error" not in result
    assert result["hostname"] == hostname
    assert result["processType"] == "mongod"


def test_process_lifecycle_restart_a_process(
    client: OpsManagerClient,
    project_with_cluster: dict[str, Any],
    cluster: dict[str, Any],
) -> None:
    resource = client.process_lifecycle_resource
    project_id = _project_id(project_with_cluster)
    host_port, hostname = _target_process(client, project_id, cluster["id"])

    path_params = ProcessLifecycleResource.RestartAProcessPathParams(
        group_id=project_id, host_port=host_port
    )
    # dryRun makes Ops Manager validate the request without publishing the change, so the
    # running process is left untouched.
    query_params = ProcessLifecycleResource.RestartAProcessQueryParams(dry_run=True)
    result = resource.restart_a_process(path_params, query_params)

    _assert_returns_process(result, hostname)
    assert result["lastRestart"] is not None


def test_process_lifecycle_resync_a_process(
    client: OpsManagerClient,
    project_with_cluster: dict[str, Any],
    cluster: dict[str, Any],
) -> None:
    resource = client.process_lifecycle_resource
    project_id = _project_id(project_with_cluster)
    host_port, hostname = _target_process(client, project_id, cluster["id"])

    path_params = ProcessLifecycleResource.ResyncAProcessPathParams(
        group_id=project_id, host_port=host_port
    )
    query_params = ProcessLifecycleResource.ResyncAProcessQueryParams(dry_run=True)
    result = resource.resync_a_process(path_params, query_params)

    assert result is not None
    # Ops Manager rejects a resync for any member that still has votes. Both the validated
    # request and that documented rejection are acceptable outcomes of the dry run.
    if "error" in result:
        assert result["error"] == 400
        assert result["errorCode"] == "PROCESS_RESYNC_REQUIRES_NON_VOTING"
    else:
        assert result["hostname"] == hostname
        assert result["lastResync"] is not None


def test_process_lifecycle_shut_down_a_process(
    client: OpsManagerClient,
    project_with_cluster: dict[str, Any],
    cluster: dict[str, Any],
) -> None:
    resource = client.process_lifecycle_resource
    project_id = _project_id(project_with_cluster)
    host_port, hostname = _target_process(client, project_id, cluster["id"])

    path_params = ProcessLifecycleResource.ShutDownAProcessPathParams(
        group_id=project_id, host_port=host_port
    )
    query_params = ProcessLifecycleResource.ShutDownAProcessQueryParams(dry_run=True)
    result = resource.shut_down_a_process(path_params, query_params)

    _assert_returns_process(result, hostname)
    assert result["disabled"] is True


def test_process_lifecycle_start_a_process(
    client: OpsManagerClient,
    project_with_cluster: dict[str, Any],
    cluster: dict[str, Any],
) -> None:
    resource = client.process_lifecycle_resource
    project_id = _project_id(project_with_cluster)
    host_port, hostname = _target_process(client, project_id, cluster["id"])

    path_params = ProcessLifecycleResource.StartAProcessPathParams(
        group_id=project_id, host_port=host_port
    )
    query_params = ProcessLifecycleResource.StartAProcessQueryParams(dry_run=True)
    result = resource.start_a_process(path_params, query_params)

    _assert_returns_process(result, hostname)
    assert result["disabled"] is False


def test_process_lifecycle_reports_unknown_process(
    client: OpsManagerClient,
    project_with_cluster: dict[str, Any],
) -> None:
    resource = client.process_lifecycle_resource

    path_params = ProcessLifecycleResource.RestartAProcessPathParams(
        group_id=_project_id(project_with_cluster), host_port="unknown-host:27017"
    )
    result = resource.restart_a_process(
        path_params, ProcessLifecycleResource.RestartAProcessQueryParams(dry_run=True)
    )

    assert result is not None
    assert result["error"] == 404
    assert result["errorCode"] == "PROCESS_NOT_FOUND"


@pytest.mark.skip(
    reason=(
        "Destructive without dryRun: restarts a live MongoDB process and publishes the "
        "change. Run only against a disposable deployment."
    )
)
def test_process_lifecycle_restart_a_process_publishes_change(
    client: OpsManagerClient,
    project_with_cluster: dict[str, Any],
    cluster: dict[str, Any],
) -> None:
    resource = client.process_lifecycle_resource
    project_id = _project_id(project_with_cluster)
    host_port, hostname = _target_process(client, project_id, cluster["id"])

    path_params = ProcessLifecycleResource.RestartAProcessPathParams(
        group_id=project_id, host_port=host_port
    )
    result = resource.restart_a_process(path_params, None)

    _assert_returns_process(result, hostname)
    assert result["lastRestart"] is not None
