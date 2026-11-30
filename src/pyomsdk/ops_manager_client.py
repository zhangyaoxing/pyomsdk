
from importlib.metadata import version
from httpx import Auth, DigestAuth, Client
from .resources import AccessListResource
from .resources import BackupDaemonResource
from .resources import ProjectBackupJobResource
from .resources import OplogStoreResource
from .resources import S3OplogResource
from .resources import FileSystemStoreResource
from .resources import BlockstoreResource
from .resources import S3CompatibleBlockstoreV20Resource
from .resources import S3CompatibleBlockstoreResource
from .resources import SyncStoreResource
from .resources import KeyVaultResource
from .resources import LicenseKeysResource
from .resources import GlobalAppSettingsResource
from .resources import AgentsResource
from .resources import AlertConfigurationsResource
from .resources import AlertsResource
from .resources import GlobalAccessListResource
from .resources import GlobalApiKeysResource
from .resources import OrganizationApiKeysResource
from .resources import OrganizationAccessListsResource
from .resources import ApiKeysOnProjectsResource
from .resources import ConfigurationResource
from .resources import AutomationResource
from .resources import DeploymentRegionsResource
from .resources import BackupConfigurationsResource
from .resources import SnapshotScheduleResource
from .resources import MigrateToMongodbAtlasResource
from .resources import ClustersResource
from .resources import FeatureControlPoliciesResource
from .resources import DatabasesResource
from .resources import ServerUsageResource
from .resources import DisksResource
from .resources import EventsResource
from .resources import GlobalEventsResource
from .resources import GlobalAlertConfigurationsResource
from .resources import GlobalAlertsResource
from .resources import ProjectsResource
from .resources import HostsV20Resource
from .resources import HostsResource
from .resources import ImportDeploymentsResource
from .resources import OrganizationsResource
from .resources import BackupEncryptionKeysResource
from .resources import LogCollectionJobsResource
from .resources import MaintenanceWindowsResource
from .resources import MeasurementsResource
from .resources import ServerLogCollectionJobsResource
from .resources import PerformanceAdvisorResource
from .resources import ProcessLifecycleResource
from .resources import ReElectionJobsResource
from .resources import RestoreJobsResource
from .resources import RootResource
from .resources import SnapshotsResource
from .resources import TeamsResource
from .resources import TelemetryResource
from .resources import IntegrationSettingsResource
from .resources import UsersResource
from .resources import VersionManifestResource



class OpsManagerClient:
    def __init__(
        self, base_url: str, public_key: str, private_key: str, timeout: float = 30.0
    ) -> None:
        ver_num: str = version("pyomsdk")
        assert base_url and public_key and private_key, "Base URL, public key, and private key are required to initialize the OpsManagerClient."
        auth: Auth = DigestAuth(public_key, private_key)
        self._client = Client(
            base_url=f"{base_url.rstrip('/')}",
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
                "User-Agent": f"pyomsdk/{ver_num}",
            },
            timeout=timeout,
            auth=auth,
        )
    
    @property
    def access_list_resource(self) -> AccessListResource:
        r"""Get the resource object for AccessListResource resource."""
        return AccessListResource(self._client)
    @property
    def backup_daemon_resource(self) -> BackupDaemonResource:
        r"""Get the resource object for BackupDaemonResource resource."""
        return BackupDaemonResource(self._client)
    @property
    def project_backup_job_resource(self) -> ProjectBackupJobResource:
        r"""Get the resource object for ProjectBackupJobResource resource."""
        return ProjectBackupJobResource(self._client)
    @property
    def oplog_store_resource(self) -> OplogStoreResource:
        r"""Get the resource object for OplogStoreResource resource."""
        return OplogStoreResource(self._client)
    @property
    def s3_oplog_resource(self) -> S3OplogResource:
        r"""Get the resource object for S3OplogResource resource."""
        return S3OplogResource(self._client)
    @property
    def file_system_store_resource(self) -> FileSystemStoreResource:
        r"""Get the resource object for FileSystemStoreResource resource."""
        return FileSystemStoreResource(self._client)
    @property
    def blockstore_resource(self) -> BlockstoreResource:
        r"""Get the resource object for BlockstoreResource resource."""
        return BlockstoreResource(self._client)
    @property
    def s3_compatible_blockstore_v20_resource(self) -> S3CompatibleBlockstoreV20Resource:
        r"""Get the resource object for S3CompatibleBlockstoreV20Resource resource."""
        return S3CompatibleBlockstoreV20Resource(self._client)
    @property
    def s3_compatible_blockstore_resource(self) -> S3CompatibleBlockstoreResource:
        r"""Get the resource object for S3CompatibleBlockstoreResource resource."""
        return S3CompatibleBlockstoreResource(self._client)
    @property
    def sync_store_resource(self) -> SyncStoreResource:
        r"""Get the resource object for SyncStoreResource resource."""
        return SyncStoreResource(self._client)
    @property
    def key_vault_resource(self) -> KeyVaultResource:
        r"""Get the resource object for KeyVaultResource resource."""
        return KeyVaultResource(self._client)
    @property
    def license_keys_resource(self) -> LicenseKeysResource:
        r"""Get the resource object for LicenseKeysResource resource."""
        return LicenseKeysResource(self._client)
    @property
    def global_app_settings_resource(self) -> GlobalAppSettingsResource:
        r"""Get the resource object for GlobalAppSettingsResource resource."""
        return GlobalAppSettingsResource(self._client)
    @property
    def agents_resource(self) -> AgentsResource:
        r"""Get the resource object for AgentsResource resource."""
        return AgentsResource(self._client)
    @property
    def alert_configurations_resource(self) -> AlertConfigurationsResource:
        r"""Get the resource object for AlertConfigurationsResource resource."""
        return AlertConfigurationsResource(self._client)
    @property
    def alerts_resource(self) -> AlertsResource:
        r"""Get the resource object for AlertsResource resource."""
        return AlertsResource(self._client)
    @property
    def global_access_list_resource(self) -> GlobalAccessListResource:
        r"""Get the resource object for GlobalAccessListResource resource."""
        return GlobalAccessListResource(self._client)
    @property
    def global_api_keys_resource(self) -> GlobalApiKeysResource:
        r"""Get the resource object for GlobalApiKeysResource resource."""
        return GlobalApiKeysResource(self._client)
    @property
    def organization_api_keys_resource(self) -> OrganizationApiKeysResource:
        r"""Get the resource object for OrganizationApiKeysResource resource."""
        return OrganizationApiKeysResource(self._client)
    @property
    def organization_access_lists_resource(self) -> OrganizationAccessListsResource:
        r"""Get the resource object for OrganizationAccessListsResource resource."""
        return OrganizationAccessListsResource(self._client)
    @property
    def api_keys_on_projects_resource(self) -> ApiKeysOnProjectsResource:
        r"""Get the resource object for ApiKeysOnProjectsResource resource."""
        return ApiKeysOnProjectsResource(self._client)
    @property
    def configuration_resource(self) -> ConfigurationResource:
        r"""Get the resource object for ConfigurationResource resource."""
        return ConfigurationResource(self._client)
    @property
    def automation_resource(self) -> AutomationResource:
        r"""Get the resource object for AutomationResource resource."""
        return AutomationResource(self._client)
    @property
    def deployment_regions_resource(self) -> DeploymentRegionsResource:
        r"""Get the resource object for DeploymentRegionsResource resource."""
        return DeploymentRegionsResource(self._client)
    @property
    def backup_configurations_resource(self) -> BackupConfigurationsResource:
        r"""Get the resource object for BackupConfigurationsResource resource."""
        return BackupConfigurationsResource(self._client)
    @property
    def snapshot_schedule_resource(self) -> SnapshotScheduleResource:
        r"""Get the resource object for SnapshotScheduleResource resource."""
        return SnapshotScheduleResource(self._client)
    @property
    def migrate_to_mongodb_atlas_resource(self) -> MigrateToMongodbAtlasResource:
        r"""Get the resource object for MigrateToMongodbAtlasResource resource."""
        return MigrateToMongodbAtlasResource(self._client)
    @property
    def clusters_resource(self) -> ClustersResource:
        r"""Get the resource object for ClustersResource resource."""
        return ClustersResource(self._client)
    @property
    def feature_control_policies_resource(self) -> FeatureControlPoliciesResource:
        r"""Get the resource object for FeatureControlPoliciesResource resource."""
        return FeatureControlPoliciesResource(self._client)
    @property
    def databases_resource(self) -> DatabasesResource:
        r"""Get the resource object for DatabasesResource resource."""
        return DatabasesResource(self._client)
    @property
    def server_usage_resource(self) -> ServerUsageResource:
        r"""Get the resource object for ServerUsageResource resource."""
        return ServerUsageResource(self._client)
    @property
    def disks_resource(self) -> DisksResource:
        r"""Get the resource object for DisksResource resource."""
        return DisksResource(self._client)
    @property
    def events_resource(self) -> EventsResource:
        r"""Get the resource object for EventsResource resource."""
        return EventsResource(self._client)
    @property
    def global_events_resource(self) -> GlobalEventsResource:
        r"""Get the resource object for GlobalEventsResource resource."""
        return GlobalEventsResource(self._client)
    @property
    def global_alert_configurations_resource(self) -> GlobalAlertConfigurationsResource:
        r"""Get the resource object for GlobalAlertConfigurationsResource resource."""
        return GlobalAlertConfigurationsResource(self._client)
    @property
    def global_alerts_resource(self) -> GlobalAlertsResource:
        r"""Get the resource object for GlobalAlertsResource resource."""
        return GlobalAlertsResource(self._client)
    @property
    def projects_resource(self) -> ProjectsResource:
        r"""Get the resource object for ProjectsResource resource."""
        return ProjectsResource(self._client)
    @property
    def hosts_v20_resource(self) -> HostsV20Resource:
        r"""Get the resource object for HostsV20Resource resource."""
        return HostsV20Resource(self._client)
    @property
    def hosts_resource(self) -> HostsResource:
        r"""Get the resource object for HostsResource resource."""
        return HostsResource(self._client)
    @property
    def import_deployments_resource(self) -> ImportDeploymentsResource:
        r"""Get the resource object for ImportDeploymentsResource resource."""
        return ImportDeploymentsResource(self._client)
    @property
    def organizations_resource(self) -> OrganizationsResource:
        r"""Get the resource object for OrganizationsResource resource."""
        return OrganizationsResource(self._client)
    @property
    def backup_encryption_keys_resource(self) -> BackupEncryptionKeysResource:
        r"""Get the resource object for BackupEncryptionKeysResource resource."""
        return BackupEncryptionKeysResource(self._client)
    @property
    def log_collection_jobs_resource(self) -> LogCollectionJobsResource:
        r"""Get the resource object for LogCollectionJobsResource resource."""
        return LogCollectionJobsResource(self._client)
    @property
    def maintenance_windows_resource(self) -> MaintenanceWindowsResource:
        r"""Get the resource object for MaintenanceWindowsResource resource."""
        return MaintenanceWindowsResource(self._client)
    @property
    def measurements_resource(self) -> MeasurementsResource:
        r"""Get the resource object for MeasurementsResource resource."""
        return MeasurementsResource(self._client)
    @property
    def server_log_collection_jobs_resource(self) -> ServerLogCollectionJobsResource:
        r"""Get the resource object for ServerLogCollectionJobsResource resource."""
        return ServerLogCollectionJobsResource(self._client)
    @property
    def performance_advisor_resource(self) -> PerformanceAdvisorResource:
        r"""Get the resource object for PerformanceAdvisorResource resource."""
        return PerformanceAdvisorResource(self._client)
    @property
    def process_lifecycle_resource(self) -> ProcessLifecycleResource:
        r"""Get the resource object for ProcessLifecycleResource resource."""
        return ProcessLifecycleResource(self._client)
    @property
    def re_election_jobs_resource(self) -> ReElectionJobsResource:
        r"""Get the resource object for ReElectionJobsResource resource."""
        return ReElectionJobsResource(self._client)
    @property
    def restore_jobs_resource(self) -> RestoreJobsResource:
        r"""Get the resource object for RestoreJobsResource resource."""
        return RestoreJobsResource(self._client)
    @property
    def root_resource(self) -> RootResource:
        r"""Get the resource object for RootResource resource."""
        return RootResource(self._client)
    @property
    def snapshots_resource(self) -> SnapshotsResource:
        r"""Get the resource object for SnapshotsResource resource."""
        return SnapshotsResource(self._client)
    @property
    def teams_resource(self) -> TeamsResource:
        r"""Get the resource object for TeamsResource resource."""
        return TeamsResource(self._client)
    @property
    def telemetry_resource(self) -> TelemetryResource:
        r"""Get the resource object for TelemetryResource resource."""
        return TelemetryResource(self._client)
    @property
    def integration_settings_resource(self) -> IntegrationSettingsResource:
        r"""Get the resource object for IntegrationSettingsResource resource."""
        return IntegrationSettingsResource(self._client)
    @property
    def users_resource(self) -> UsersResource:
        r"""Get the resource object for UsersResource resource."""
        return UsersResource(self._client)
    @property
    def version_manifest_resource(self) -> VersionManifestResource:
        r"""Get the resource object for VersionManifestResource resource."""
        return VersionManifestResource(self._client)
