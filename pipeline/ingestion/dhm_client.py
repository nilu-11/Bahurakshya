from __future__ import annotations

from typing import Any

import httpx


class DHMClient:
    def __init__(self, api_key: str, base_url: str) -> None:
        self.api_key = api_key
        self.base_url = base_url

    async def fetch_station_data(self, station_id: str) -> dict[str, Any]:
        headers = {"Authorization": f"Bearer {self.api_key}"}
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                f"{self.base_url}/stations/{station_id}",
                headers=headers,
            )
            response.raise_for_status()
            return response.json()
