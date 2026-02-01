import requests
import json


class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def fetch_data(self, endpoint, params=None, limit=10):

        try:
            url = f"{self.base_url}/{endpoint}"
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()  # Raise an error for bad responses
            return response.json()[:limit]
        except requests.RequestException as e:
            print(f"Fetching data from backup")

            with open("resource/data.json", "r", encoding="utf-8") as file:
                return json.load(file)[:limit]
