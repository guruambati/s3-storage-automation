import os
import time
from pathlib import Path

import pytest
from botocore.exceptions import EndpointConnectionError, ClientError

from s3_storage_automation.client import S3TestClient
from s3_storage_automation.config import load_config


def pytest_configure(config):
    Path("reports").mkdir(exist_ok=True)


@pytest.fixture(scope="session")
def s3_client() -> S3TestClient:
    client = S3TestClient(load_config())
    # Give LocalStack a short readiness window in local and CI runs.
    for _ in range(20):
        try:
            client.client.list_buckets()
            return client
        except EndpointConnectionError:
            time.sleep(1)
    client.client.list_buckets()
    return client


@pytest.fixture
def bucket(s3_client: S3TestClient):
    bucket_name = s3_client.unique_bucket_name("bucket")
    s3_client.create_bucket(bucket_name)
    yield bucket_name
    s3_client.delete_bucket_force(bucket_name)
