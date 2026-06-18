import pytest

from s3_storage_automation.checksum import sha256_bytes


@pytest.mark.smoke
@pytest.mark.lifecycle
def test_upload_download_and_delete_object(bucket, s3_client):
    key = "documents/test-object.txt"
    payload = b"NetApp StorageGRID S3-compatible validation sample"

    s3_client.put_object(bucket, key, payload)

    downloaded = s3_client.get_object_bytes(bucket, key)
    assert downloaded == payload
    assert sha256_bytes(downloaded) == sha256_bytes(payload)

    s3_client.client.delete_object(Bucket=bucket, Key=key)
    assert key not in s3_client.list_keys(bucket)


@pytest.mark.lifecycle
def test_versioning_preserves_multiple_object_versions(bucket, s3_client):
    s3_client.enable_versioning(bucket)
    key = "versioned/config.json"

    first = s3_client.put_object(bucket, key, b'{"version":1}')
    second = s3_client.put_object(bucket, key, b'{"version":2}')

    versions = s3_client.client.list_object_versions(Bucket=bucket, Prefix=key).get("Versions", [])
    assert len(versions) >= 2
    assert first.get("VersionId") != second.get("VersionId")
