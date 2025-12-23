from gql import Client, gql
from gql.transport.requests import RequestsHTTPTransport

class GraphQLClient:
    def __init__(self, url: str):
        transport = RequestsHTTPTransport(url=url, verify=True, retries=3)
        self.client = Client(transport=transport, fetch_schema_from_transport=True)

    def execute_query(self, query: str, variables: dict = None):
        return self.client.execute(gql(query), variable_values=variables)
