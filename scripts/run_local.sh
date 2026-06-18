#!/usr/bin/env bash
set -euo pipefail

export PYTHONPATH=src
export S3_ENDPOINT_URL=${S3_ENDPOINT_URL:-http://localhost:4566}
export AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID:-test}
export AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY:-test}
export AWS_DEFAULT_REGION=${AWS_DEFAULT_REGION:-us-east-1}
export S3_BUCKET_PREFIX=${S3_BUCKET_PREFIX:-guru-s3-automation-local}

pytest tests "$@"
