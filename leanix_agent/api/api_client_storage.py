"""
storage API Client.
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

    def getavatar(self, user_id: str, **kwargs) -> Any:
        """Retrieve a user's avatar"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/users/{user_id}/avatar",
            params=params_dict,
            data=None,
        )

    def setavatar(self, user_id: str, **kwargs) -> Any:
        """Update a user's avatar"""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT",
            endpoint=f"/users/{user_id}/avatar",
            params=params_dict,
            data=None,
        )

    def deleteavatar(self, user_id: str, **kwargs) -> Any:
        """Delete a user avatar"""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/users/{user_id}/avatar",
            params=params_dict,
            data=None,
        )

    def getlogo(self, workspace_id: str, fact_sheet_id: str, **kwargs) -> Any:
        """Retrieve a fact sheet logo"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/workspaces/{workspace_id}/factSheets/{fact_sheet_id}/logo",
            params=params_dict,
            data=None,
        )

    def setlogo(self, workspace_id: str, fact_sheet_id: str, **kwargs) -> Any:
        """Assign a logo to a fact sheet"""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT",
            endpoint=f"/workspaces/{workspace_id}/factSheets/{fact_sheet_id}/logo",
            params=params_dict,
            data=None,
        )

    def deletelogo(self, workspace_id: str, fact_sheet_id: str, **kwargs) -> Any:
        """Delete a fact sheet logo"""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/workspaces/{workspace_id}/factSheets/{fact_sheet_id}/logo",
            params=params_dict,
            data=None,
        )

    def getfiles(self, _workspace_id: str, workspace_id: str, **kwargs) -> Any:
        """Retrieve a list of workspace files"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/workspaces/{workspace_id}/files",
            params=params_dict,
            data=None,
        )

    def addfiletoworkspace(self, workspace_id: str, **kwargs) -> Any:
        """Upload a new file."""
        params_dict = kwargs.copy()

        return self._request(
            method="POST",
            endpoint=f"/workspaces/{workspace_id}/files",
            params=params_dict,
            data=None,
        )

    def deletefiles(self, workspace_id: str, **kwargs) -> Any:
        """Delete workspace files"""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/workspaces/{workspace_id}/files",
            params=params_dict,
            data=None,
        )

    def getfile(self, workspace_id: str, file_id: str, **kwargs) -> Any:
        """Retrieve workspace file"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/workspaces/{workspace_id}/files/{file_id}",
            params=params_dict,
            data=None,
        )

    def deletefile(self, workspace_id: str, file_id: str, **kwargs) -> Any:
        """Delete workspace file"""
        params_dict = kwargs.copy()

        return self._request(
            method="DELETE",
            endpoint=f"/workspaces/{workspace_id}/files/{file_id}",
            params=params_dict,
            data=None,
        )

    def getfilecontent(self, workspace_id: str, file_id: str, **kwargs) -> Any:
        """Retrieve workspace file contents"""
        params_dict = kwargs.copy()

        return self._request(
            method="GET",
            endpoint=f"/workspaces/{workspace_id}/files/{file_id}/content",
            params=params_dict,
            data=None,
        )

    def setfileowner(self, workspace_id: str, file_id: str, **kwargs) -> Any:
        """Update file owner"""
        params_dict = kwargs.copy()

        return self._request(
            method="PUT",
            endpoint=f"/workspaces/{workspace_id}/files/{file_id}/owner",
            params=params_dict,
            data=None,
        )
