import os
import pprint

import requests
from dotenv import load_dotenv

load_dotenv(".venv/.env")
TOKEN_ENDPOINT = "https://test.api.amadeus.com/v1/security/oauth2/token"
SHOP_ENDPOINT = "https://test.api.amadeus.com/v2/shopping/flight-offers"
IATA_ENDPOINT = "https://test.api.amadeus.com/v1/reference-data/locations/cities"

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        self.apikey = os.environ['AMADEUS_API_KEY']
        self.secret = os.environ['AMADEUS_SECRET']
        self.token = self.get_new_token()

    def get_new_token(self):
        header = {'Content-Type': 'application/x-www-form-urlencoded'}
        data = {"grant_type": "client_credentials",
                "client_id": self.apikey,
                "client_secret": self.secret}
        response = requests.post(TOKEN_ENDPOINT, headers=header, data=data)
        print(f"Your token expires in {response.json()['expires_in']} seconds")
        return response.json()['access_token']

    def get_flight_code(self, city):
        header = {"Authorization": f"Bearer {self.token}"}
        param = {
            "keyword": city,
            "max": "1",
            "include": "AIRPORTS",
        }
        response = requests.get(IATA_ENDPOINT, headers=header, params=param)
        try:
            res = response.json()["data"][0]['iataCode']
        except IndexError:
            print(f"IndexError: No IATA code found for {city}.")
            return "N/A"
        except KeyError:
            print(f"KeyError: No IATA code found for {city}.")
            return "Not Found"
        return res

    def check_flights(self, origin, destination, date, return_date):
        header = {"Authorization": f"Bearer {self.token}"}
        param = {"originLocationCode": origin,
            "destinationLocationCode": destination,
            "departureDate": date,
            "returnDate": return_date,
            "adults": 1,
            "nonStop": "false",
            "currencyCode": "EUR",
            "max": "3",
        }
        response = requests.get(SHOP_ENDPOINT, headers=header, params=param)
        try:
            res = response.json()
        except IndexError:
            print(f"IndexError: No IATA code found for {origin}.")
            return "N/A"
        return res