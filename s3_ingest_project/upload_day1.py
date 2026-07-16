import os
from pathlib import Path

from s3_ingest import S3IngestClient

BUCKET = os.getenv("S3_BUCKET")

client = S3IngestClient()

for file in Path("day1").glob("*"):

    key = (
        f"raw/"
        f"year=2026/"
        f"month=07/"
        f"day=16/"
        f"{file.name}"
    )

    client.upload_file(
        str(file),
        BUCKET,
        key
    )
