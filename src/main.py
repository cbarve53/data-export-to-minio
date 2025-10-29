import os
from fetch_data import fetch_github_repos
from export_data import export_to_csv
from upload_to_minio import get_minio_client, ensure_bucket, upload_file

def main():
    username = os.environ.get('GITHUB_USERNAME', 'torvalds')
    out_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    bucket = os.environ.get('MINIO_BUCKET', 'data-landing')

    print(f"Fetching repos for {username}...")
    repos = fetch_github_repos(username, per_page=50)
    print(f"Fetched {len(repos)} items.")

    local_path, object_key = export_to_csv(repos, out_dir)
    print(f"Wrote local file: {local_path}")
    print(f"Prepared object key: {object_key}")

    client = get_minio_client()
    ensure_bucket(client, bucket)

    print(f"Uploading {local_path} to bucket '{bucket}' at key '{object_key}'...")
    upload_file(client, bucket, local_path, object_key)
    print(f"✅ Upload complete. Stored at s3://{bucket}/{object_key}")

if __name__ == '__main__':
    main()
