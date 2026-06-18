import pytest
from botocore.exceptions import ClientError


@pytest.mark.resilience
def test_duplicate_bucket_create_returns_controlled_error(bucket, s3_client):
    with pytest.raises(ClientError) as error:
        s3_client.create_bucket(bucket)

    assert error.value.response["Error"]["Code"] in {
        "BucketAlreadyOwnedByYou",
        "BucketAlreadyExists",
        "409",
    }


@pytest.mark.resilience
def test_delete_non_empty_bucket_is_handled_by_force_cleanup(bucket, s3_client):
    s3_client.put_object(bucket, "cleanup/file.txt", b"cleanup required")
    s3_client.delete_bucket_force(bucket)

    bucket_names = [bucket["Name"] for bucket in s3_client.client.list_buckets()["Buckets"]]
    assert bucket not in bucket_names
