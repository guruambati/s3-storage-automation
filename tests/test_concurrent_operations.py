from concurrent.futures import ThreadPoolExecutor, as_completed

import pytest

from s3_storage_automation.checksum import sha256_bytes


@pytest.mark.integrity
@pytest.mark.resilience
def test_concurrent_object_upload_and_readback(bucket, s3_client):
    """Validate object consistency under concurrent write/read access patterns."""
    object_count = 20
    payloads = {
        f"concurrent/object-{index}.txt": f"payload-{index}".encode("utf-8")
        for index in range(object_count)
    }

    def upload_and_verify(item):
        key, payload = item
        expected_checksum = sha256_bytes(payload)
        s3_client.put_object(bucket, key, payload, metadata={"sha256": expected_checksum})
        downloaded = s3_client.get_object_bytes(bucket, key)
        return key, sha256_bytes(downloaded), expected_checksum

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(upload_and_verify, item) for item in payloads.items()]
        results = [future.result() for future in as_completed(futures)]

    assert len(results) == object_count
    for key, actual_checksum, expected_checksum in results:
        assert actual_checksum == expected_checksum, f"Checksum mismatch for {key}"
