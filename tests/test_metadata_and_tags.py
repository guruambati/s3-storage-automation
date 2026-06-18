import pytest


@pytest.mark.metadata
def test_object_metadata_is_persisted(bucket, s3_client):
    key = "metadata/sample.txt"
    metadata = {"owner": "qa-automation", "classification": "test-data"}

    s3_client.put_object(bucket, key, b"metadata validation", metadata=metadata)
    head = s3_client.head_object(bucket, key)

    assert head["Metadata"]["owner"] == "qa-automation"
    assert head["Metadata"]["classification"] == "test-data"


@pytest.mark.metadata
def test_object_tags_are_persisted(bucket, s3_client):
    key = "tags/sample.txt"
    tags = {"env": "local", "suite": "s3-storage-automation"}

    s3_client.put_object(bucket, key, b"tag validation", tags=tags)
    response = s3_client.client.get_object_tagging(Bucket=bucket, Key=key)
    actual_tags = {tag["Key"]: tag["Value"] for tag in response["TagSet"]}

    assert actual_tags == tags
