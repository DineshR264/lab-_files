from botocore.exceptions import EndpointConnectionError
from s3_ingest.client import retry


@retry(max_attempts=3,base_delay=1)
def demo():
    raise EndpointConnectionError(endpoint_url="fake")

demo()
