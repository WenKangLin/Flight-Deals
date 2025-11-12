#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from pprint import pprint
import time

import flight_data
from notification_manager import NotificationManager
from data_manager import DataManager
from flight_search import FlightSearch
from datetime import datetime, timedelta

ORIGIN = "DUB"

#========== Data Manager ==========
data_manager = DataManager()
data = data_manager.get_data()

#========== Flight Search ==========
flight_search = FlightSearch()
for i in data:
    if i['iataCode'] == "":
        i['iataCode'] = flight_search.get_flight_code(i["city"])
data_manager.data = data
# data_manager.update_data()

tomorrow = datetime.now() + timedelta(days=1)
tomorrow = tomorrow.strftime("%Y-%m-%d")
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))
six_month_from_today = six_month_from_today.strftime("%Y-%m-%d")

msg = ""
for i, destination in enumerate(data):
    print(f"Getting flights for {destination}")
    flights = flight_search.check_flights(
        ORIGIN,
        destination["iataCode"],
        tomorrow,
        six_month_from_today,
    )
    time.sleep(2)
    cheapest_flight = flight_data.find_cheapest(flights)
    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
        data_manager.data[i]["lowestPrice"] = cheapest_flight.price
        data_manager.update_data()
        print(f"{destination['city']}: £{cheapest_flight.price}")
        msg += (f"Low price alert! Only £{cheapest_flight.price} to fly "
                f"from {cheapest_flight.origin} to {cheapest_flight.destination}, "
                f"on {cheapest_flight.date} until {cheapest_flight.return_date}.\n")

if msg is None:
    msg += "No new cheapest flights.\n"
    for destination in data:
        msg += f"{destination["city"]} : {destination['lowestPrice']}\n"

#========== Notification ==========
noti = NotificationManager()

#noti.send(msg)
