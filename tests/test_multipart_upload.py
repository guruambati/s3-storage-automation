import os

import pytest

from s3_storage_automation.checksum import sha256_bytes


@pytest.mark.multipart
def test_multipart_upload_reassembles_object_correctly(bucket, s3_client):
    key = "multipart/large-object.bin"
    parts = [os.urandom(5 * 1024 * 1024), os.urandom(5 * 1024 * 1024)]
    expected_payload = b"".join(parts)

    s3_client.multipart_upload(bucket, key, parts)
    downloaded = s3_client.get_object_bytes(bucket, key)

    assert len(downloaded) == len(expected_payload)
    assert sha256_bytes(downloaded) == sha256_bytes(expected_payload)
