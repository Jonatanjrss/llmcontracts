import time


from llama_cloud import LlamaCloud
from decouple import config
from llama_cloud._types import FileTypes
from llama_cloud.types import ExtractConfigurationParam

from schemas import Resume


LLAMA_CLOUD_API_KEY = config('LLAMA_CLOUD_API_KEY')


def llama_extract(file: FileTypes):
    client = LlamaCloud(api_key=LLAMA_CLOUD_API_KEY)

    # Upload a file to extract from
    file_obj = client.files.create(file=file, purpose="extract")

    # Extract data from document
    job = client.extract.create(
        file_input=file_obj.id,
        configuration=ExtractConfigurationParam(data_schema=Resume.model_json_schema(),
                                                extraction_target="per_doc",
                                                tier="cost_effective"),
    )

    # Poll for completion
    while job.status not in ("COMPLETED", "FAILED", "CANCELLED"):
        time.sleep(2)
        job = client.extract.get(job.id)

    return job.extract_result
