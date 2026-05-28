import requests

from config import API_URL


def send_to_api(data):

    response = requests.post(

        API_URL,

        json=data,

        headers={
            "Content-Type": "application/json"
        }
    )

    return response.status_code, response.text