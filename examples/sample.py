from harbor_client import HarborAPIClient
from harbor_client.types import RunState, JobsListRequestSort

client = HarborAPIClient(
    harbor_api_version="YOUR_HARBOR_API_VERSION",
)
response = client.jobs.list(
    task=["task"],
    state="queued",
    name="name",
    q="q",
    agent_name=["agent_name"],
    agent_version=["agent_version"],
    model_name=["model_name"],
    model_provider=["model_provider"],
    reasoning_effort=["reasoning_effort"],
    source=["source"],
    created_after="created_after",
    created_before="created_before",
    organization_id="5bb6973f-CD22-d84f-32A9-AAbB79F17F5c",
    page_size="50",
    cursor="cursor",
    sort="id",
)
for item in response:
    print(item)
# alternatively, you can paginate page-by-page
for page in response.iter_pages():
    print(page)
