from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class S3Config:
    endpoint_url: str | None
    access_key_id: str
    secret_access_key: str
    region: str
    bucket_prefix: str


def load_config() -> S3Config:
    return S3Config(
        endpoint_url=os.getenv("S3_ENDPOINT_URL", "http://localhost:4566"),
        access_key_id=os.getenv("AWS_ACCESS_KEY_ID", "test"),
        secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY", "test"),
        region=os.getenv("AWS_DEFAULT_REGION", "us-east-1"),
        bucket_prefix=os.getenv("S3_BUCKET_PREFIX", "guru-s3-automation"),
    )
