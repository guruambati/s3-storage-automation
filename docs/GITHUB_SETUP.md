# GitHub Setup Guide

Use these steps to publish this project to your GitHub profile.

## 1. Create the repository on GitHub

Go to GitHub and create a new public repository:

- Repository name: `s3-storage-automation`
- Visibility: Public
- Description: `Python/PyTest framework for validating S3-compatible object storage APIs with LocalStack, Docker, and GitHub Actions.`
- Do not initialize with README, .gitignore, or license because this project already includes them.

## 2. Push from your laptop

From the folder where you extracted the zip file:

```bash
cd s3-storage-automation

git init
git branch -M main
git add .
git commit -m "Initial S3 object storage automation framework"

git remote add origin https://github.com/guruambati/s3-storage-automation.git
git push -u origin main
```

## 3. Add GitHub topics

On the repo page, click the gear icon beside **About** and add:

```text
python, pytest, boto3, s3, localstack, docker, github-actions, test-automation, sdet, object-storage, storage-testing
```

## 4. Verify GitHub Actions

Open:

```text
https://github.com/guruambati/s3-storage-automation/actions
```

Confirm the `S3 Object Storage Automation Tests` workflow is green.

## 5. Pin the repo to your profile

Go to your GitHub profile:

```text
https://github.com/guruambati
```

Click **Customize your pins** and pin `s3-storage-automation`.
