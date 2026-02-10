import os
import requests
from dotenv import load_dotenv


class ReqResClient:
    def __init__(self) -> None:
        load_dotenv()
        base_url = os.getenv("REQRES_BASE_URL", "https://reqres.in").rstrip("/")
        api_key = os.getenv("REQRES_API_KEY")

        if not api_key:
            raise RuntimeError("Missing REQRES_API_KEY. Add it to your .env file.")

        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
                "User-Agent": "demo-api-automation/1.0 (pytest; requests)",
                "x-api-key": api_key,
            }
        )

    def get(self, path: str, **kwargs):
        return self.session.get(f"{self.base_url}{path}", timeout=15, **kwargs)

    def post(self, path: str, json: dict, **kwargs):
        return self.session.post(f"{self.base_url}{path}", json=json, timeout=15, **kwargs)
