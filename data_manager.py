import pprint

import requests
import os
from dotenv import load_dotenv

load_dotenv(".venv/.env")
SHEETY_ENDPOINT = "https://api.sheety.co/52172dd5633db170a6802388fcbd9275/flightDeals/prices"

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.auth = {"Authorization": os.environ["SHEETY_AUTH"]}
        self.data = {}

    def get_data(self):
        response = requests.get(SHEETY_ENDPOINT, headers=self.auth)
        data = response.json()
        pprint.pprint(data)
        self.data = data["prices"]
        return self.data

    def update_data(self):
        for city in self.data:
            new_data = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }
            response = requests.put(
                url=f"{SHEETY_ENDPOINT}/{city['iataCode']}",
                json=new_data,
                headers=self.auth
            )
            print(response.text)
