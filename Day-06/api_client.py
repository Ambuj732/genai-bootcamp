import requests
from typing import Optional, Dict, Any


class APIClient:
    """
    Modular REST API Client structured similarly to the OpenAI Python SDK.
    Encapsulates base URL, default headers, request execution, timeouts, and exception handling.
    """

    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com", timeout: int = 10):
        """
        Initializes the APIClient with a base URL, timeout, and persistent session headers.
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json; charset=UTF-8",
            "User-Agent": "AI-User-API-Explorer/1.0"
        })

    def _build_url(self, endpoint: str) -> str:
        """
        Helper method to construct the full URL.
        """
        clean_endpoint = endpoint.lstrip("/")
        return f"{self.base_url}/{clean_endpoint}"

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Optional[requests.Response]:
        """
        Sends an HTTP GET request to retrieve resources.
        """
        url = self._build_url(endpoint)
        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response
        except requests.Timeout:
            print(f"[Error] GET request to '{url}' timed out after {self.timeout}s.")
        except requests.HTTPError as e:
            print(f"[Error] HTTP Error {e.response.status_code}: {e}")
        except requests.RequestException as e:
            print(f"[Error] Network/Request failed: {e}")
        return None

    def post(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> Optional[requests.Response]:
        """
        Sends an HTTP POST request to create a new resource.
        """
        url = self._build_url(endpoint)
        try:
            response = self.session.post(url, json=json, timeout=self.timeout)
            response.raise_for_status()
            return response
        except requests.Timeout:
            print(f"[Error] POST request to '{url}' timed out after {self.timeout}s.")
        except requests.HTTPError as e:
            print(f"[Error] HTTP Error {e.response.status_code}: {e}")
        except requests.RequestException as e:
            print(f"[Error] Network/Request failed: {e}")
        return None

    def patch(self, endpoint: str, json: Optional[Dict[str, Any]] = None) -> Optional[requests.Response]:
        """
        Sends an HTTP PATCH request to partially update an existing resource.
        """
        url = self._build_url(endpoint)
        try:
            response = self.session.patch(url, json=json, timeout=self.timeout)
            response.raise_for_status()
            return response
        except requests.Timeout:
            print(f"[Error] PATCH request to '{url}' timed out after {self.timeout}s.")
        except requests.HTTPError as e:
            print(f"[Error] HTTP Error {e.response.status_code}: {e}")
        except requests.RequestException as e:
            print(f"[Error] Network/Request failed: {e}")
        return None

    def delete(self, endpoint: str) -> Optional[requests.Response]:
        """
        Sends an HTTP DELETE request to remove an existing resource.
        """
        url = self._build_url(endpoint)
        try:
            response = self.session.delete(url, timeout=self.timeout)
            response.raise_for_status()
            return response
        except requests.Timeout:
            print(f"[Error] DELETE request to '{url}' timed out after {self.timeout}s.")
        except requests.HTTPError as e:
            print(f"[Error] HTTP Error {e.response.status_code}: {e}")
        except requests.RequestException as e:
            print(f"[Error] Network/Request failed: {e}")
        return None
