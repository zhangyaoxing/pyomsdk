import pytest

from pyomsdk.ops_manager_client import OpsManagerClient
from pyomsdk.resources.license_keys_resource import LicenseKeysResource

# Pylint does not understand pytest fixture injection and reports false positives.
# pylint: disable=redefined-outer-name


def test_license_keys_get_key_manager_id(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource

    result = resource.get_key_manager_id(None)
    assert result is not None
    assert "error" not in result
    holder_id = result.get("holderId")
    assert isinstance(holder_id, str)
    assert holder_id != ""


def test_license_keys_get_status(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource

    result = resource.get_status(None)
    assert result is not None
    assert "error" not in result
    assert isinstance(result["licenses"], list)
    assert isinstance(result["activeEntitlements"], dict)
    assert "enforcement" in result


def test_license_keys_get_status_with_envelope(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource

    result = resource.get_status(LicenseKeysResource.GetStatusQueryParams(envelope=True))
    assert result is not None
    assert "error" not in result
    assert result["status"] == 200
    assert isinstance(result["content"]["licenses"], list)


def test_license_keys_recompute_status(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource

    result = resource.recompute_status(None)
    assert result is not None
    assert "error" not in result
    # The recalculated status has the same shape as the regular status response.
    assert isinstance(result["licenses"], list)
    assert "enforcement" in result


def test_license_keys_get_release_receipt_reports_unknown_artifact(
    client: OpsManagerClient,
) -> None:
    resource = client.license_keys_resource

    path_params = LicenseKeysResource.GetReleaseReceiptPathParams(artifact_id="0" * 24)
    result = resource.get_release_receipt(path_params, None)
    assert result is not None
    assert result["error"] == 404
    assert result["errorCode"] == "ARTIFACT_NOT_FOUND"


@pytest.mark.skip(
    reason=(
        "Destructive: installs a signed license key and needs a real key file. "
        "Run only against a disposable Ops Manager installation."
    )
)
def test_license_keys_install(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource

    result = resource.install(None)
    assert result is not None
    assert "error" not in result


@pytest.mark.skip(
    reason=(
        "Destructive: releases an installed license key from the installation. "
        "Run only against a disposable Ops Manager installation."
    )
)
def test_license_keys_release(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource
    status = resource.get_status(None)
    licenses = status.get("licenses") or []
    assert licenses, "No license key installed, nothing to release"

    path_params = LicenseKeysResource.ReleasePathParams(artifact_id=licenses[0]["artifactId"])
    result = resource.release(path_params, None)
    assert result is not None
    assert "error" not in result


@pytest.mark.skip(
    reason=(
        "Destructive: rotates the installation identity key and invalidates every "
        "installed license key. Run only against a disposable Ops Manager installation."
    )
)
def test_license_keys_rotate_identity_key(client: OpsManagerClient) -> None:
    resource = client.license_keys_resource

    result = resource.rotate_identity_key(None)
    assert result is not None
    assert "error" not in result
