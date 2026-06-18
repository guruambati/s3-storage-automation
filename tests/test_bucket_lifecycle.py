import pytest


@pytest.mark.smoke
@pytest.mark.lifecycle
def test_create_list_and_delete_bucket(s3_client):
    bucket_name = s3_client.unique_bucket_name("lifecycle")
    s3_client.create_bucket(bucket_name)

    bucket_names = [bucket["Name"] for bucket in s3_client.client.list_buckets()["Buckets"]]
    assert bucket_name in bucket_names

    s3_client.delete_bucket_force(bucket_name)
    bucket_names_after_delete = [bucket["Name"] for bucket in s3_client.client.list_buckets()["Buckets"]]
    assert bucket_name not in bucket_names_after_delete
