
import os

from app.storage.local_storage import (
    save_document as save_local_document,
    delete_document as delete_local_document,
)

from app.storage.s3_storage import (
    save_document as save_s3_document,
    delete_document as delete_s3_document,
)


def get_storage_backend():
    backend = os.environ.get("STORAGE_BACKEND", "local").lower()

    if backend not in ("local", "s3"):
        raise ValueError("Unsupported storage backend.")

    return backend


def save_document(file_bytes, extension, document_type):
    backend = get_storage_backend()

    if backend == "s3":
        return save_s3_document(
            file_bytes,
            extension,
            document_type,
        )

    return save_local_document(
        file_bytes,
        extension,
        document_type,
    )


def delete_document(storage_key, document_type):
    backend = get_storage_backend()

    if backend == "s3":
        return delete_s3_document(storage_key, document_type)

    return delete_local_document(storage_key, document_type)




def save_resume(file_bytes, extension):
    return save_document(file_bytes, extension, "resume")


def delete_resume(storage_key):
    return delete_document(storage_key, "resume")