
import mimetypes
import os
from pathlib import Path
from uuid import uuid4

import boto3
from botocore.config import Config
from dotenv import load_dotenv

load_dotenv()

ALLOWED_EXTENSIONS = {".pdf", ".docx"}

STORAGE_DIRECTORIES = {
    "resume": "resumes",
    "job_description": "job_descriptions",
}


def get_s3_client():
    required_settings = [
        "AWS_ENDPOINT_URL_S3",
        "AWS_ACCESS_KEY_ID",
        "AWS_SECRET_ACCESS_KEY",
        "AWS_REGION",
        "S3_BUCKET_NAME",
    ]

    missing = [
        setting for setting in required_settings
        if not os.environ.get(setting)
    ]

    if missing:
        raise ValueError(
            f"Missing S3 configuration: {', '.join(missing)}"
        )

    return boto3.client(
        "s3",
        endpoint_url=os.environ["AWS_ENDPOINT_URL_S3"],
        aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
        region_name=os.environ["AWS_REGION"],
        config=Config(
            signature_version="s3v4",
            s3={"addressing_style": "path"},
        ),
    )


def save_document(file_bytes, extension, document_type):
    if document_type not in STORAGE_DIRECTORIES:
        raise ValueError("Unsupported document type.")

    if not file_bytes:
        raise ValueError("Document content cannot be empty.")

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported document extension.")

    folder = STORAGE_DIRECTORIES[document_type]
    filename = f"{uuid4().hex}{extension}"
    storage_key = f"{folder}/{filename}"

    content_type = mimetypes.guess_type(filename)[0]

    client = get_s3_client()

    client.put_object(
        Bucket=os.environ["S3_BUCKET_NAME"],
        Key=storage_key,
        Body=file_bytes,
        ContentType=content_type or "application/octet-stream",
    )

    return storage_key


def delete_document(storage_key, document_type):
    if document_type not in STORAGE_DIRECTORIES:
        raise ValueError("Unsupported document type.")

    folder = STORAGE_DIRECTORIES[document_type]
    prefix = f"{folder}/"

    if not isinstance(storage_key, str):
        raise ValueError("Invalid storage key.")

    if not storage_key.startswith(prefix):
        raise ValueError("Invalid storage key.")

    filename = storage_key[len(prefix):]

    if (
        not filename
        or Path(filename).name != filename
        or "/" in filename
        or "\\" in filename
    ):
        raise ValueError("Invalid storage key.")

    client = get_s3_client()

    client.delete_object(
        Bucket=os.environ["S3_BUCKET_NAME"],
        Key=storage_key,
    )
