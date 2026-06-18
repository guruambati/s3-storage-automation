# S3 Object Storage Automation Framework

![Python](https://img.shields.io/badge/Python-3.12-blue) ![PyTest](https://img.shields.io/badge/Test-PyTest-green) ![S3](https://img.shields.io/badge/API-S3--Compatible-orange) [![S3 Tests](https://github.com/guruambati/s3-storage-automation/actions/workflows/s3-tests.yml/badge.svg)](https://github.com/guruambati/s3-storage-automation/actions/workflows/s3-tests.yml)

A Python/PyTest automation framework for validating S3-compatible object storage APIs. The project is designed to run locally against LocalStack and can be pointed to AWS S3, MinIO, Ceph RGW, or NetApp StorageGRID-style S3-compatible endpoints through environment variables.

## Why this project exists

Object storage platforms must reliably support bucket lifecycle operations, object upload/download, metadata, access controls, multipart uploads, and data integrity validation. This framework demonstrates how an SDET can validate those behaviors using repeatable automated tests, CI/CD, and containerized infrastructure.

## Tech stack

- Python
- PyTest
- Boto3
- Docker
- LocalStack
- GitHub Actions
- SHA-256 checksum validation
- HTML test reporting

## What this demonstrates

This is a portfolio-grade SDET framework focused on backend API validation, data integrity, CI/CD execution, and distributed-storage style failure scenarios. It is intentionally endpoint-configurable so the same tests can run against LocalStack locally and other S3-compatible systems with environment-variable changes.

## Covered validation areas

- Bucket lifecycle: create, list, delete
- Object lifecycle: upload, download, delete
- Object metadata validation
- Object tag validation
- Versioning validation
- Multipart upload validation
- SHA-256 data integrity checks
- Access-control and negative scenarios
- Pre-signed URL download validation
- Failure handling and cleanup
- Concurrent object upload/readback validation
- CI/CD nightly execution with GitHub Actions

## Architecture

```text
PyTest test suites
        |
        v
S3TestClient wrapper around boto3
        |
        v
S3-compatible endpoint
(LocalStack / AWS S3 / MinIO / StorageGRID-style endpoint)
```

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/guruambati/s3-storage-automation.git
cd s3-storage-automation
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start LocalStack

```bash
docker compose up -d localstack
```

### 5. Run the tests

```bash
PYTHONPATH=src pytest tests
```

Run tests in parallel:

```bash
PYTHONPATH=src pytest -n auto tests
```

Or use the helper script:

```bash
./scripts/run_local.sh
```

### 6. View the HTML report

```text
reports/s3_test_report.html
```

## Running against another S3-compatible backend

Update these environment variables:

```bash
export S3_ENDPOINT_URL="https://your-s3-compatible-endpoint"
export AWS_ACCESS_KEY_ID="your-access-key"
export AWS_SECRET_ACCESS_KEY="your-secret-key"
export AWS_DEFAULT_REGION="us-east-1"
export S3_BUCKET_PREFIX="guru-s3-automation"
PYTHONPATH=src pytest tests
```

For AWS S3, you may unset `S3_ENDPOINT_URL` depending on your environment.

## Test categories

Run a specific category:

```bash
PYTHONPATH=src pytest -m smoke tests
PYTHONPATH=src pytest -m lifecycle tests
PYTHONPATH=src pytest -m metadata tests
PYTHONPATH=src pytest -m integrity tests
PYTHONPATH=src pytest -m access tests
PYTHONPATH=src pytest -m multipart tests
PYTHONPATH=src pytest -m resilience tests
```

## CI/CD

GitHub Actions runs this framework on:

- Push to `main`
- Pull requests to `main`
- Manual workflow dispatch
- Nightly scheduled execution

The pipeline starts LocalStack, installs dependencies, runs the full PyTest suite, and uploads an HTML test report as an artifact.

## Project documentation

- [GitHub setup guide](docs/GITHUB_SETUP.md)
- [Resume snippet](docs/RESUME_SNIPPET.md)
- [Interview talk track](docs/INTERVIEW_TALK_TRACK.md)

## Suggested GitHub repository settings

- Repository name: `s3-storage-automation`
- Description: `Python/PyTest framework for validating S3-compatible object storage APIs with LocalStack, Docker, and GitHub Actions.`
- Topics: `python`, `pytest`, `boto3`, `s3`, `localstack`, `docker`, `github-actions`, `test-automation`, `sdet`, `object-storage`

## Resume alignment

This project demonstrates:

- S3-compatible object storage testing
- API automation using Python and Boto3
- Data integrity validation with SHA-256 checksums
- Dockerized test infrastructure
- CI/CD integration with GitHub Actions
- Failure handling and cleanup automation
- Portable endpoint configuration for S3-compatible systems

## Disclaimer

This project is an independent SDET portfolio project. It is not affiliated with AWS, LocalStack, NetApp, or StorageGRID.
