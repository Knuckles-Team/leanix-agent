"""
apptio_connector API Client.
"""

from typing import Any
from urllib.parse import urljoin

from leanix_agent.tls import ResolvedTLSProfile, create_leanix_session


class Api:
    def __init__(
        self,
        base_url: str,
        token: str | None = None,
        tls_profile: ResolvedTLSProfile | None = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.tls_profile, self._session = create_leanix_session(tls_profile)

    def _authenticate(self):
        auth_url = f"{self.base_url}/services/mtm/v1/oauth2/token"
        if self.token is None:
            raise ValueError("Token cannot be None for authentication")
        response = self._session.post(
            auth_url,
            auth=("apitoken", self.token),
            data={"grant_type": "client_credentials"},
            timeout=30,
        )
        if response.status_code == 200:
            token_data = response.json()
            access_token = token_data.get("access_token")
            self._session.headers.update(
                {
                    "Authorization": f"Bearer {access_token}",
                    "Content-Type": "application/json",
                }
            )

    def _request(
        self,
        method: str,
        endpoint: str,
        params: dict | None = None,
        data: dict | None = None,
    ) -> Any:
        if "Authorization" not in self._session.headers:
            self._authenticate()

        url = urljoin(self.base_url, endpoint)

        response = self._session.request(
            method=method,
            url=url,
            params=params,
            json=data,
            timeout=30,
        )
        if response.status_code >= 400:
            error_text = f"HTTP {response.status_code}"
            raise Exception(f"API error: {response.status_code} - {error_text}")

        if response.status_code == 204:
            return {"status": "success"}

        try:
            return response.json()
        except Exception:
            return {"status": "success", "text": response.text}

    def getallconfigurations(self, **kwargs) -> Any:
        """Get all configurations"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint="/configurations", params=params_dict, data=None
        )

    def upsertconfiguration(self, **kwargs) -> Any:
        """Upsert a configuration"""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT", endpoint="/configurations", params=params_dict, data=None
        )

    def getconfigurations(self, config_id: str, **kwargs) -> Any:
        """Get configuration by id"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/configurations/{config_id}",
            params=params_dict,
            data=None,
        )

    def deleteconfiguration(self, config_id: str, **kwargs) -> Any:
        """Delete a configuration"""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/configurations/{config_id}",
            params=params_dict,
            data=None,
        )

    def create(self, **kwargs) -> Any:
        """Create a new run"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/runs", params=params_dict, data=None
        )

    def getresults(self, id_: str, **kwargs) -> Any:
        """Get run results"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint=f"/runs/{id_}/results", params=params_dict, data=None
        )

    def getresultsurl(self, id_: str, **kwargs) -> Any:
        """Get results_url of a run"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/runs/{id_}/results_url",
            params=params_dict,
            data=None,
        )

    def getstats(self, id_: str, **kwargs) -> Any:
        """Get stats of a run"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint=f"/runs/{id_}/stats", params=params_dict, data=None
        )

    def getstatus(self, id_: str, **kwargs) -> Any:
        """Get run status"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint=f"/runs/{id_}/status", params=params_dict, data=None
        )

    def getwarnings(self, id_: str, **kwargs) -> Any:
        """Get warnings of a run"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/runs/{id_}/warnings",
            params=params_dict,
            data=None,
        )
