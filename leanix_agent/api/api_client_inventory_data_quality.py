"""
inventory_data_quality API Client.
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

    def refreshembeddings(self, **kwargs) -> Any:
        """Refresh embeddings"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST",
            endpoint="/recommendations/refresh",
            params=params_dict,
            data=None,
        )

    def getrecommendationsapptobc(self, data: dict | None = None, **kwargs) -> Any:
        """Get App to BC recommendations"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST",
            endpoint="/recommendations/app_to_bc",
            params=params_dict,
            data=data,
        )

    def getrecommendationsagenttobc(self, data: dict | None = None, **kwargs) -> Any:
        """Get Agent to BC recommendations"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST",
            endpoint="/recommendations/agent_to_bc",
            params=params_dict,
            data=data,
        )

    def submitfeedback(self, data: dict | None = None, **kwargs) -> Any:
        """Submit feedback"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST",
            endpoint="/feedback/recommendations",
            params=params_dict,
            data=data,
        )

    def submitfeedback_1(self, data: dict | None = None, **kwargs) -> Any:
        """Submit feedback"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/feedback", params=params_dict, data=data
        )

    def submitdqicardfeedback(self, data: dict | None = None, **kwargs) -> Any:
        """Submit DQI Card feedback"""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/feedback/dqi_cards", params=params_dict, data=data
        )

    def getdatamodel(self, **kwargs) -> Any:
        """Call GET /api/v1/datamodel"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint="/api/v1/datamodel", params=params_dict, data=None
        )

    def getrelationnames(self, **kwargs) -> Any:
        """Call GET /api/v1/datamodel/relation-names"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint="/api/v1/datamodel/relation-names",
            params=params_dict,
            data=None,
        )

    def getfactsheettypes(self, **kwargs) -> Any:
        """Call GET /api/v1/datamodel/factsheet-types"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint="/api/v1/datamodel/factsheet-types",
            params=params_dict,
            data=None,
        )
