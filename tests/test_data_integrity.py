import os

import pytest

from s3_storage_automation.checksum import sha256_bytes


@pytest.mark.integrity
@pytest.mark.parametrize("size_bytes", [1, 1024, 1024 * 1024])
def test_uploaded_object_checksum_matches_downloaded_object(bucket, s3_client, size_bytes):
    key = f"integrity/object-{size_bytes}.bin"
    payload = os.urandom(size_bytes)

    expected_checksum = sha256_bytes(payload)
    s3_client.put_object(bucket, key, payload, metadata={"sha256": expected_checksum})

    downloaded = s3_client.get_object_bytes(bucket, key)
    actual_checksum = sha256_bytes(downloaded)
    metadata_checksum = s3_client.head_object(bucket, key)["Metadata"]["sha256"]

    assert actual_checksum == expected_checksum
    assert metadata_checksum == expected_checksum
