import requests
import swiftype_app_search
from .exceptions import InvalidCredentials, NonExistentRecord, RecordAlreadyExists, BadRequest, Forbidden


class SwiftypeRequestSession:

    def __init__(self, api_key, base_url):
        """TODO: Implement this function"""
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        })

    def raise_if_error(self, response):
        """TODO: Implement this function"""
        if response.status_code == 401:
            raise InvalidCredentials("Invalid API credentials")
        elif response.status_code == 403:
            raise Forbidden("Access forbidden")
        elif response.status_code == 404:
            raise NonExistentRecord("Record does not exist")
        elif response.status_code == 409:
            raise RecordAlreadyExists("Record already exists")
        elif response.status_code == 400:
            raise BadRequest("Bad request")
        elif response.status_code >= 400:
            response.raise_for_status()

    def request(self, http_method, endpoint, base_url=None, **kwargs):
        """TODO: Implement this function"""
        url = (base_url or self.base_url) + endpoint
        response = self.session.request(http_method, url, **kwargs)
        self.raise_if_error(response)
        return response.json()

    def request_ignore_response(self, http_method, endpoint, base_url=None,
        **kwargs):
        """TODO: Implement this function"""
        url = (base_url or self.base_url) + endpoint
        response = self.session.request(http_method, url, **kwargs)
        self.raise_if_error(response)
