import logging
import random
import time

from functools import wraps

import boto3

from botocore.exceptions import (
    ClientError,
    EndpointConnectionError
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def retry(max_attempts=5, base_delay=1):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(
                1,
                max_attempts + 1
            ):

                try:
                    return func(
                        *args,
                        **kwargs
                    )

                except (
                    ClientError,
                    EndpointConnectionError
                ) as error:

                    if attempt == max_attempts:

                        logger.error(
                            "Max retries reached"
                        )

                        raise

                    delay = (
                        base_delay *
                        (2 ** (attempt - 1))
                    )

                    logger.warning(
                        f"Retry {attempt}/{max_attempts}"
                    )

                    time.sleep(delay)

        return wrapper

    return decorator


class S3IngestClient:

    def __init__(
        self,
        profile_name=None,
        region_name=None
    ):

        session = boto3.Session(
            profile_name=profile_name,
            region_name=region_name
        )

        self.s3 = session.client("s3")

    @retry()
    def upload_file(
        self,
        file_path,
        bucket,
        key
    ):

        self.s3.upload_file(
            file_path,
            bucket,
            key
        )

        logger.info(
            f"Uploaded {file_path}"
        )

    @retry()
    def list_objects(
        self,
        bucket,
        prefix=""
    ):

        return self.s3.list_objects_v2(
            Bucket=bucket,
            Prefix=prefix
        )

    @retry()
    def download_file(
        self,
        bucket,
        key,
        destination
    ):

        self.s3.download_file(
            bucket,
            key,
            destination
        )

        logger.info(
            f"Downloaded {key}"
        )

    @retry()
    def generate_presigned_url(
        self,
        bucket,
        key,
        expiration=3600
    ):

        return self.s3.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": bucket,
                "Key": key
            },
            ExpiresIn=expiration
        )
