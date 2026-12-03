class CarrierClient:
    """HTTP client for the carrier's tracking API, one shared aiohttp session."""

    def __init__(self, session, base_url):
        self._session = session
        self._base_url = base_url

    async def track(self, tracking_number):
        async with self._session.get(f"{self._base_url}/parcels/{tracking_number}") as response:
            response.raise_for_status()
            body = await response.json()
            return body["status"]
