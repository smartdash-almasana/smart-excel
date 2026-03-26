import requests


def send_findings(backend_url: str, data: dict) -> requests.Response:
    response = requests.post(backend_url, json=data, timeout=30)
    print(response.status_code)
    print(response.text)
    return response
