from __future__ import annotations

import uuid
from typing import Any

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

from .config import S3Config


class S3TestClient:
    """Small wrapper around boto3 for S3-compatible storage validation.

    Works with LocalStack, AWS S3, MinIO, Ceph RGW, and NetApp StorageGRID-style
    S3-compatible endpoints by changing environment variables only.
    """

    def __init__(self, config: S3Config):
        self.config = config
        self.client = boto3.client(
            "s3",
            endpoint_url=config.endpoint_url,
            aws_access_key_id=config.access_key_id,
            aws_secret_access_key=config.secret_access_key,
            region_name=config.region,
            config=Config(s3={"addressing_style": "path"}),
        )

    def unique_bucket_name(self, suffix: str = "test") -> str:
        return f"{self.config.bucket_prefix}-{suffix}-{uuid.uuid4().hex[:12]}".lower()

    def create_bucket(self, bucket_name: str) -> None:
        if self.config.region == "us-east-1":
            self.client.create_bucket(Bucket=bucket_name)
        else:
            self.client.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={"LocationConstraint": self.config.region},
            )

    def enable_versioning(self, bucket_name: str) -> None:
        self.client.put_bucket_versioning(
            Bucket=bucket_name,
            VersioningConfiguration={"Status": "Enabled"},
        )

    def delete_bucket_force(self, bucket_name: str) -> None:
        try:
            versions = self.client.list_object_versions(Bucket=bucket_name)
            objects_to_delete: list[dict[str, str]] = []
            for version in versions.get("Versions", []):
                objects_to_delete.append({"Key": version["Key"], "VersionId": version["VersionId"]})
            for marker in versions.get("DeleteMarkers", []):
                objects_to_delete.append({"Key": marker["Key"], "VersionId": marker["VersionId"]})
            if objects_to_delete:
                self.client.delete_objects(Bucket=bucket_name, Delete={"Objects": objects_to_delete})

            objects = self.client.list_objects_v2(Bucket=bucket_name)
            remaining = [{"Key": item["Key"]} for item in objects.get("Contents", [])]
            if remaining:
                self.client.delete_objects(Bucket=bucket_name, Delete={"Objects": remaining})

            self.client.delete_bucket(Bucket=bucket_name)
        except ClientError as exc:
            error_code = exc.response.get("Error", {}).get("Code")
            if error_code not in {"NoSuchBucket", "404"}:
                raise

    def put_object(
        self,
        bucket_name: str,
        key: str,
        body: bytes,
        metadata: dict[str, str] | None = None,
        tags: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        kwargs: dict[str, Any] = {"Bucket": bucket_name, "Key": key, "Body": body}
        if metadata:
            kwargs["Metadata"] = metadata
        if tags:
            kwargs["Tagging"] = "&".join(f"{k}={v}" for k, v in tags.items())
        return self.client.put_object(**kwargs)

    def get_object_bytes(self, bucket_name: str, key: str) -> bytes:
        response = self.client.get_object(Bucket=bucket_name, Key=key)
        return response["Body"].read()

    def head_object(self, bucket_name: str, key: str) -> dict[str, Any]:
        return self.client.head_object(Bucket=bucket_name, Key=key)

    def list_keys(self, bucket_name: str) -> list[str]:
        response = self.client.list_objects_v2(Bucket=bucket_name)
        return [item["Key"] for item in response.get("Contents", [])]

    def put_bucket_policy_deny_all(self, bucket_name: str) -> None:
        policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Deny",
                    "Principal": "*",
                    "Action": "s3:GetObject",
                    "Resource": f"arn:aws:s3:::{bucket_name}/*",
                }
            ],
        }
        import json
        self.client.put_bucket_policy(Bucket=bucket_name, Policy=json.dumps(policy))

    def multipart_upload(self, bucket_name: str, key: str, parts: list[bytes]) -> str:
        upload = self.client.create_multipart_upload(Bucket=bucket_name, Key=key)
        upload_id = upload["UploadId"]
        completed_parts = []
        try:
            for index, part in enumerate(parts, start=1):
                result = self.client.upload_part(
                    Bucket=bucket_name,
                    Key=key,
                    UploadId=upload_id,
                    PartNumber=index,
                    Body=part,
                )
                completed_parts.append({"ETag": result["ETag"], "PartNumber": index})
            self.client.complete_multipart_upload(
                Bucket=bucket_name,
                Key=key,
                UploadId=upload_id,
                MultipartUpload={"Parts": completed_parts},
            )
            return upload_id
        except Exception:
            self.client.abort_multipart_upload(Bucket=bucket_name, Key=key, UploadId=upload_id)
            raise
