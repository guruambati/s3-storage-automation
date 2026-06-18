import pytest
import requests


@pytest.mark.access
def test_presigned_url_download_returns_original_object(bucket, s3_client):
    """Validate temporary pre-signed access for an uploaded object."""
    key = "presigned/report.txt"
    payload = b"temporary presigned URL validation"
    s3_client.put_object(bucket, key, payload)

    url = s3_client.client.generate_presigned_url(
        ClientMethod="get_object",
        Params={"Bucket": bucket, "Key": key},
        ExpiresIn=300,
    )

    response = requests.get(url, timeout=10)
    assert response.status_code == 200
    assert response.content == payload
