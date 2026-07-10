"""
HTTP client for Golf4Watch.

Responsibilities:
- Authenticate with Golf4Watch
- Maintain an authenticated session
- Download authenticated pages

This module deliberately does NOT parse HTML.
"""

from __future__ import annotations

import requests
from bs4 import BeautifulSoup


class AuthenticationError(Exception):
    """Raised when Golf4Watch authentication fails."""


class Golf4WatchClient:
    """Client for interacting with the Golf4Watch website."""

    BASE_URL = "https://golf4watch.com"

    def __init__(self) -> None:
        self._session = requests.Session()
        self._logged_in = False

    @property
    def logged_in(self) -> bool:
        """Return True if the client is authenticated."""
        return self._logged_in

    def login(self, email: str, password: str) -> None:
        """
        Authenticate with Golf4Watch.

        Raises:
            AuthenticationError: if login fails.
        """

        #
        # Step 1: Download the login page.
        #
        response = self._session.get(f"{self.BASE_URL}/login")
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        token = soup.find(
            "meta",
            attrs={"name": "csrf-token"},
        )

        if token is None:
            raise AuthenticationError(
                "Unable to locate CSRF token."
            )

        #
        # Step 2: Submit credentials.
        #
        payload = {
            "_token": token["content"],
            "email": email,
            "password": password,
            "remember": "on",
        }

        headers = {
            "Referer": f"{self.BASE_URL}/login",
            "Origin": self.BASE_URL,
            "User-Agent": (
                "Mozilla/5.0 "
                "(Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/137.0 Safari/537.36"
            ),
        }

        response = self._session.post(
            f"{self.BASE_URL}/login",
            data=payload,
            headers=headers,
            allow_redirects=True,
        )

        response.raise_for_status()

        if response.url.endswith("/login"):
            raise AuthenticationError(
                "Invalid email or password."
            )

        self._logged_in = True

    def get(self, path: str) -> str:
        """
        Download an authenticated page.

        Args:
            path:
                Example:
                    /rounds
                    /rounds/337410

        Returns:
            HTML as a string.
        """

        if not self.logged_in:
            raise AuthenticationError(
                "Not logged in."
            )

        response = self._session.get(
            f"{self.BASE_URL}{path}"
        )

        response.raise_for_status()

        return response.text

    def get_rounds_page(self) -> str:
        """Return the HTML for the rounds overview page."""
        return self.get("/rounds")

    def get_round_page(self, round_id: int) -> str:
        """Return the HTML for a single round."""
        return self.get(f"/rounds/{round_id}")