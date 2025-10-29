# Data Export to MinIO

## Project Description
This project extends the Simple Data Export App to upload exported datasets to a **MinIO** (S3-compatible) object store.
The exporter fetches data from the GitHub REST API, writes a CSV locally, partitions data by date, and uploads the file to a landing/raw zone in MinIO.

## Key Features
- Fetch JSON data from a public API (GitHub)
- Export to CSV and partition by date: `raw/YYYY/MM/DD/filename.csv`
- Upload to MinIO using the official Python SDK (`minio`)
- Configurable using environment variables for credentials, endpoint, and bucket

## Project Structure
```
data-export-to-minio/
├── src/
│   ├── fetch_data.py
│   ├── export_data.py
│   ├── upload_to_minio.py
│   └── main.py
├── data/                       # local output (example)
├── requirements.txt
└── README.md
```

## Environment Variables (optional)
- `MINIO_ENDPOINT` (default: `localhost:30090`)
- `MINIO_ACCESS_KEY` (default: `minioadmin`)
- `MINIO_SECRET_KEY` (default: `minioadminpass`)
- `MINIO_SECURE` (`true` or `false`, default: `false`)
- `MINIO_BUCKET` (default: `data-landing`)
- `GITHUB_USERNAME` (default: `torvalds`)

## How it works
1. Fetch repositories from GitHub for the configured username.
2. Export the results to a CSV file locally under `data/`.
3. Create (if not exists) a MinIO bucket and upload the file to the partitioned path under the `raw/` prefix, e.g. `raw/2025/10/28/github_repos_20251028_223012.csv`.

## Run locally (example)
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. (Optional) Start a local MinIO instance (for example using the Kubernetes manifests in the other repo you created, or run MinIO standalone):
```bash
docker run -p 9000:9000 -p 9001:9001 \
  -e MINIO_ROOT_USER=minioadmin \
  -e MINIO_ROOT_PASSWORD=minioadminpass \
  quay.io/minio/minio server /data --console-address ":9001"
```

If you're running MinIO with NodePort as in the k8s manifests, set `MINIO_ENDPOINT=localhost:30090`.

3. Run the exporter (example):
```bash
export MINIO_ENDPOINT=localhost:30090
export MINIO_ACCESS_KEY=minioadmin
export MINIO_SECRET_KEY=minioadminpass
export MINIO_BUCKET=data-landing
python src/main.py
```

4. Verify upload:
Use the MinIO console (e.g. http://localhost:30091) or `mc` to inspect `data-landing` and the `raw/` prefix.

## Notes & Next steps
- For very large datasets consider streaming uploads, multipart uploads, or breaking exports into many smaller files (e.g., hourly partitions).
- Add unit tests and retries for network robustness.
- Optionally add metadata manifests (e.g., a `_SUCCESS` file or a JSON schema alongside each partition).
