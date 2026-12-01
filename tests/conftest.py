import os
from typing import Any, Optional
from pathlib import Path
import pytest
from pyomsdk import OpsManagerClient
from tests.shared.accesslist import add_accesslist, delete_accesslist, random_ip
from tests.shared.org_accesslist import add_org_access_list_entry, delete_org_access_list_entry
from tests.shared.org_api_key import create_org_api_key, delete_org_api_key
from tests.shared.org import create_org, delete_org
from tests.shared.user import add_user, get_user_info, delete_user
from tests.shared.project import create_project, delete_project
from tests.shared.agent import create_agent_api_key, delete_agent_api_key


def _load_env_file() -> None:
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return

    for line in env_path.read_text().splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue

        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file()


@pytest.fixture(name="client")
def get_client():
    public_key = os.getenv("PUBLIC_KEY", "")
    private_key = os.getenv("PRIVATE_KEY", "")
    base_url = os.getenv("BASE_URL", "")
    client = OpsManagerClient(base_url=base_url, public_key=public_key, private_key=private_key)
    yield client


@pytest.fixture(name="user")
def new_user(client: OpsManagerClient):
    user = add_user(client, get_user_info())
    yield user
    delete_user(client, user["id"])


@pytest.fixture(name="org")
def new_organization(client: OpsManagerClient):
    org = create_org(client, "Temp Org for Testing")
    yield org
    org_id = org.get("id")
    assert org_id is not None, "Organization ID should not be None"
    delete_org(client, org_id)


@pytest.fixture(name="project")
def new_project(client: OpsManagerClient, org: dict):
    project = create_project(client, org["id"])
    yield project
    delete_project(client, project["id"])


@pytest.fixture(name="project_with_cluster")
def get_project_with_cluster(client: OpsManagerClient):
    project_resource = client.projects_resource
    project_name = "MongoDB"
    project = project_resource.get_by_name(
        project_resource.GetByNamePathParams(group_name=project_name), None
    )
    if project is None:
        pytest.skip(f"Project with name '{project_name}' not found, skipping test.")
    yield project


@pytest.fixture(name="cluster")
def get_cluster(client: OpsManagerClient, project_with_cluster: dict[str, Any]) -> dict[str, Any]:
    cluster_resource = client.clusters_resource
    pid: Optional[str] = project_with_cluster.get("id")
    assert pid is not None, "Project ID should not be None"
    clusters = cluster_resource.get_all_from_one_project(
        cluster_resource.GetAllFromOneProjectPathParams(project_id=pid), None
    )
    if not clusters or "results" not in clusters or not clusters["results"]:
        pytest.skip(
            f"No clusters found in project '{project_with_cluster['name']}', skipping test."
        )
    return clusters["results"][0]


@pytest.fixture(name="host")
def get_host(client: OpsManagerClient, project_with_cluster: dict[str, Any]) -> dict[str, Any]:
    """Return every host of the project that `project_with_cluster` points to."""
    resource = client.hosts_resource
    project_id: Optional[str] = project_with_cluster.get("id")
    assert project_id is not None, "Project ID should not be None"
    result = resource.get_by_hostname_and_port(
        resource.GetByHostnameAndPortPathParams(
            project_id=project_id, hostname="mongo_1_1", port="27017"
        ),
        None,
    )
    host: dict[str, Any] = result or {}
    if not host:
        pytest.skip(f"No hosts found in project '{project_with_cluster['name']}', skipping test.")
    return host


@pytest.fixture(name="api_key")
def new_api_key(client: OpsManagerClient, project: dict):
    api_key = create_agent_api_key(client, project["id"])
    yield api_key
    api_key_id = api_key.get("id") or api_key.get("_id")
    if api_key_id:
        delete_agent_api_key(client, api_key_id, project["id"])


@pytest.fixture(name="user_with_access_list_entry")
def user_with_access_list_entry_fixture(
    client: OpsManagerClient,
    user: dict,
):
    ip_address = random_ip()
    add_accesslist(client, user["id"], ip_address)
    yield user, ip_address
    delete_accesslist(client, user["id"], ip_address)


@pytest.fixture(name="backup_daemon")
def get_daemon(client: OpsManagerClient):
    """Helper function to get a backup daemon."""
    resource = client.backup_daemon_resource
    all_result = resource.get_all(None)
    items: list[dict[str, Any]] = all_result.get("results", [])

    yield items[0]


@pytest.fixture(name="org_api_key")
def get_org_api_key(client: OpsManagerClient, org: dict):
    """Helper function to create an organization API key."""
    api_key = create_org_api_key(client, org["id"], "Test API Key")
    yield api_key
    delete_org_api_key(client, org["id"], api_key["id"])


@pytest.fixture(name="org_access_list_entry")
def get_org_access_list_entry(client: OpsManagerClient, org, org_api_key):
    """Helper function to create an organization access list entry."""
    entry = add_org_access_list_entry(
        client,
        api_key_id=org_api_key["id"],
        org_id=org["id"],
        ip_addr="192.168.1.1",
    )
    yield entry
    delete_org_access_list_entry(client, org_api_key["id"], org["id"], "192.168.1.1")
