import requests

class APIService:

    def __init__(self, url):
        self.url = url

    def fetch_data(self):
        try:
            response = requests.get(self.url, timeout=5)

            if response.status_code == 200:
                print("API data fetched successfully.")
                return response.json()
            else:
                print("API Error:", response.status_code)
                return None

        except requests.exceptions.RequestException as e:
            print("Network Error:", e)
            return None
