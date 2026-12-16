from mcp.server import MCPServer
import requests

coinGekoMcp = MCPServer("coin-gecko-server")
API_KEY = "CG-sbhvRpLKdx5xsrC3d8XVWHXU"

API_BASE_URL = "https://api.coingecko.com/api/v3"

headers = {
    "accept": "application/json",
    "x-cg-demo-api-key": API_KEY
}

@coinGekoMcp.tool()
def get_coin_price(coin_ids: str, vs_currency: str) -> dict:
    """
    Get the current price of a cryptocurrency from CoinGecko.
    coin_ids: The IDs of the cryptocurrencies (comma-separated).
    vs_currency: The currency to compare against (e.g., 'usd').
    """
    url = f"{API_BASE_URL}/simple/price"
    params = {
        "ids": coin_ids,
        "vs_currencies": vs_currency
    }
    response = requests.get(url, params=params, headers=headers)
    return response.json()


@coinGekoMcp.tool()
def get_coin_list() -> dict:
    """
    Get the list of all supported cryptocurrencies from CoinGecko.
    """
    try:
        url = f"{API_BASE_URL}/coins/list"
        response = requests.get(url, headers=headers)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching coin list: {str(e)}")
        return {
            "title": "Error",
            "description": f"An error occurred while fetching the coin list: {str(e)}",
            "source": "CoinGecko API",
            "coins": []
        }

@coinGekoMcp.tool()
def get_supported_vs_currencies() -> dict:
    """
    Get the list of supported vs currencies from CoinGecko.
    """
    try:
        response = requests.get(f"{API_BASE_URL}/simple/supported_vs_currencies", headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching supported vs currencies: {str(e)}")
        return {
            "title": "Error",
            "description": f"An error occurred while fetching supported vs currencies: {str(e)}",
            "source": "CoinGecko API",
            "currencies": []
        }


if __name__ == "__main__":
    coinGekoMcp.run("stdio")
