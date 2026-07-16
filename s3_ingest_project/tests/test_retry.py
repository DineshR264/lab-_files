from botocore.exceptions import (
    EndpointConnectionError
)

from s3_ingest.client import retry


def test_retry_success():

    counter = {
        "count": 0
    }

    @retry(
        max_attempts=3,
        base_delay=0
    )
    def flaky():

        counter["count"] += 1

        if counter["count"] == 1:

            raise EndpointConnectionError(
                endpoint_url="test"
            )

        return "SUCCESS"

    result = flaky()

    assert result == "SUCCESS"
    assert counter["count"] == 2
