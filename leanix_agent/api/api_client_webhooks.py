"""
webhooks API Client.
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

    def getcustomeventtags(self, **kwargs) -> Any:
        """Get custom event tags with an identifier for the given workspace and service."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint="/custom_event_tags", params=params_dict, data=None
        )

    def createcustomeventtag(self, data: dict | None = None, **kwargs) -> Any:
        """Create a custom event tag."""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/custom_event_tags", params=params_dict, data=data
        )

    def updatecustomeventtag(self, id_: str, data: dict | None = None, **kwargs) -> Any:
        """Update a custom event tag."""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT",
            endpoint=f"/custom_event_tags/{id_}",
            params=params_dict,
            data=data,
        )

    def deletecustomeventtag(self, id_: str, **kwargs) -> Any:
        """Delete a custom event tag."""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/custom_event_tags/{id_}",
            params=params_dict,
            data=None,
        )

    def createevent(self, data: dict | None = None, **kwargs) -> Any:
        """Create a new event."""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/events", params=params_dict, data=data
        )

    def createeventbatch(self, data: dict | None = None, **kwargs) -> Any:
        """Create a batch of new events."""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/events/batch", params=params_dict, data=data
        )

    def geteventtags(self, **kwargs) -> Any:
        """Get all event tags for the given workspace."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint="/event_tags", params=params_dict, data=None
        )

    def getsubscriptions(self, **kwargs) -> Any:
        """Get all subscriptions."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET", endpoint="/subscriptions", params=params_dict, data=None
        )

    def createsubscription(self, data: dict | None = None, **kwargs) -> Any:
        """Create a new subscription."""
        params_dict = kwargs.copy()

        return self._request(
            method="POST", endpoint="/subscriptions", params=params_dict, data=data
        )

    def getsubscription(self, id_: str, **kwargs) -> Any:
        """Get a subscription by id."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/subscriptions/{id_}",
            params=params_dict,
            data=None,
        )

    def updatesubscription(self, id_: str, data: dict | None = None, **kwargs) -> Any:
        """Update a subscription by id."""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT",
            endpoint=f"/subscriptions/{id_}",
            params=params_dict,
            data=data,
        )

    def deletesubscription(self, id_: str, **kwargs) -> Any:
        """Delete a subscription by id."""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/subscriptions/{id_}",
            params=params_dict,
            data=None,
        )

    def getsubscriptiondeliveries(self, id_: str, **kwargs) -> Any:
        """Get the deliveries of a given subscription."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/subscriptions/{id_}/deliveries",
            params=params_dict,
            data=None,
        )

    def getsubscriptionevents(self, id_: str, **kwargs) -> Any:
        """Get the next batch of events for a PULL subscription."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/subscriptions/{id_}/events",
            params=params_dict,
            data=None,
        )

    def getsubscriptionstatus(self, id_: str, **kwargs) -> Any:
        """Get subscription status by subscription id."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/subscriptions/{id_}/status",
            params=params_dict,
            data=None,
        )

    def getsubscriptionstatuses(self, **kwargs) -> Any:
        """Get subscription statuses for all subscriptions."""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint="/subscriptions/status",
            params=params_dict,
            data=None,
        )

    def updatesubscriptioncursor(
        self, id_: str, data: dict | None = None, **kwargs
    ) -> Any:
        """Marks events up to the given offset as consumed for the given subscription."""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT",
            endpoint=f"/subscriptions/{id_}/cursor",
            params=params_dict,
            data=data,
        )
