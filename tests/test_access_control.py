import pytest
from botocore.exceptions import ClientError


@pytest.mark.access
def test_get_missing_object_returns_not_found(bucket, s3_client):
    with pytest.raises(ClientError) as error:
        s3_client.client.get_object(Bucket=bucket, Key="missing/object.txt")

    assert error.value.response["Error"]["Code"] in {"NoSuchKey", "404"}


@pytest.mark.access
def test_bucket_policy_can_deny_object_read(bucket, s3_client):
    key = "restricted/sample.txt"
    s3_client.put_object(bucket, key, b"restricted")
    s3_client.put_bucket_policy_deny_all(bucket)

    with pytest.raises(ClientError) as error:
        s3_client.client.get_object(Bucket=bucket, Key=key)

    assert error.value.response["Error"]["Code"] in {"AccessDenied", "403"}
