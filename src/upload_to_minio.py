import os
from minio import Minio
from minio.error import S3Error

def get_minio_client():
    endpoint = os.environ.get('MINIO_ENDPOINT', 'localhost:30090')
    access_key = os.environ.get('MINIO_ACCESS_KEY', 'minioadmin')
    secret_key = os.environ.get('MINIO_SECRET_KEY', 'minioadminpass')
    # If your endpoint includes scheme, Minio will still work, but typical usage is host:port
    secure = os.environ.get('MINIO_SECURE', 'false').lower() in ('true', '1', 'yes')
    client = Minio(endpoint, access_key=access_key, secret_key=secret_key, secure=secure)
    return client

def ensure_bucket(client, bucket_name):
    try:
        if not client.bucket_exists(bucket_name):
            client.make_bucket(bucket_name)
    except S3Error as err:
        raise RuntimeError(f"MinIO error while ensuring bucket: {err}") from err

def upload_file(client, bucket_name, local_path, object_key):
    """Uploads local_path to bucket_name at object_key."""
    try:
        client.fput_object(bucket_name, object_key, local_path)
        return True
    except S3Error as err:
        raise RuntimeError(f"MinIO upload failed: {err}") from err
