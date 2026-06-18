# Interview Talk Track

## 30-second explanation

I built this as a backend SDET portfolio project to demonstrate how I would validate an S3-compatible object storage platform. The framework uses Python, PyTest, Boto3, Docker, LocalStack, and GitHub Actions. It covers bucket lifecycle, object lifecycle, metadata, versioning, multipart uploads, pre-signed access, access-control negative scenarios, SHA-256 data integrity checks, and concurrent upload/readback validation.

## Why this matters for distributed storage testing

Object storage systems must guarantee that data written through an API can be read back consistently, that metadata and access controls are preserved, and that larger or concurrent operations do not corrupt object state. This project validates those behaviors using repeatable automated tests.

## Best technical points to mention

- SHA-256 checksum is stored as object metadata and re-validated after download.
- Multipart upload verifies that split object parts are reassembled correctly.
- Concurrent operations simulate multiple clients writing and reading objects from the same bucket.
- LocalStack makes the suite reproducible without depending on a live cloud account.
- The endpoint is configurable, so the same tests can be adapted to AWS S3, MinIO, Ceph RGW, or StorageGRID-style S3-compatible endpoints.
- GitHub Actions runs the suite on push, pull request, manual dispatch, and nightly schedule.
