from zeep import Client

class SOAPClient:
    def __init__(self, wsdl_url: str):
        self.client = Client(wsdl_url)

    def call_service(self, service_name: str, **kwargs):
        service = getattr(self.client.service, service_name)
        return service(**kwargs)
