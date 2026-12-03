class SupplierClient:
    """HTTP client for the supplier's API, one shared aiohttp session."""

    def __init__(self, session, base_url):
        self._session = session
        self._base_url = base_url

    async def price_lines(self):
        async with self._session.get(f"{self._base_url}/prices.csv") as response:
            response.raise_for_status()
            return (await response.text()).splitlines()

    async def catalogue_page(self, cursor):
        params = {"cursor": cursor} if cursor else {}
        async with self._session.get(f"{self._base_url}/catalogue", params=params) as response:
            response.raise_for_status()
            return await response.json()
