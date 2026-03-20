#!/usr/bin/env python3
"""
Newbook API Base Client

This script acts as the foundational HTTP client for interacting with the Newbook REST API.
It enforces the strict rules defined in the `newbook-api-integration` skill:
1. Strict POST Enforcement
2. Dual-Authentication Handshake (Basic Auth + JSON Payload Auth)
3. Defensive Rate Limiting (Exponential Backoff / Token Bucket constraint)
4. JSON Error Parsing

Usage:
    Import this client for any autonomous Newbook API manipulations or data retrieval scripts.
"""

import sys
import json
import time
import requests
from typing import Dict, Any, Optional

class NewbookAPIException(Exception):
    pass

class NewbookClient:
    # Newbook enforces 100 requests / minute = ~0.6 seconds between requests to be perfectly safe.
    # We use 0.61 seconds to give a slight buffer.
    RATE_LIMIT_DELAY = 0.61
    last_request_time = 0.0

    def __init__(self, username: str, password: str, api_key: str, region: str = "us"):
        """
        Initialize the Newbook Client with the dual-authentication credentials.
        """
        self.username = username
        self.password = password
        self.api_key = api_key
        self.region = region
        self.base_url = f"https://api.newbook.cloud/rest"

    def _wait_for_rate_limit(self):
        """Enforces a minimum temporal delay between synchronous requests."""
        current_time = time.time()
        elapsed = current_time - self.last_request_time
        if elapsed < self.RATE_LIMIT_DELAY:
            time.sleep(self.RATE_LIMIT_DELAY - elapsed)
        self.last_request_time = time.time()

    def post(self, action_name: str, payload: Optional[Dict[str, Any]] = None) -> Any:
        """
        Execute an HTTP POST against a specific Newbook action endpoint.
        Under the strict POST Enforcement directive, All API actions use this method.
        """
        if payload is None:
            payload = {}

        # 1. Dual-Authentication Layer 2 (JSON payload)
        payload['api_key'] = self.api_key
        payload['region'] = self.region

        url = f"{self.base_url}/{action_name}"

        # 2. Defensive Rate Limiting
        self._wait_for_rate_limit()

        # 3. Dual-Authentication Layer 1 (HTTP Basic Auth)
        try:
            response = requests.post(
                url,
                json=payload,
                auth=(self.username, self.password),
                headers={'Content-Type': 'application/json'}
            )
        except requests.exceptions.RequestException as e:
            raise NewbookAPIException(f"Network error communicating with Newbook: {e}")

        # 4. JSON Error Parsing
        # The API frequently returns HTTP 200 OK even on logical failure.
        try:
            response_json = response.json()
        except json.JSONDecodeError:
            raise NewbookAPIException(f"Failed to decode JSON from Newbook response. Status: {response.status_code}. Raw: {response.text}")

        # Evaluate the specific 'success' key
        if str(response_json.get('success', 'false')).lower() == 'false':
            error_message = response_json.get('message', 'Unknown Error from Newbook.')
            raise NewbookAPIException(f"Newbook API Logical Failure: {error_message}")

        # Return the inner data
        return response_json.get('data', [])

if __name__ == "__main__":
    # Example test hook to ensure python script parses correctly.
    print("Newbook API Base Client loaded successfully.")
    sys.exit(0)
