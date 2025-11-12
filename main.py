#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from pprint import pprint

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
# data_manager.data = data
# data_manager.update_data()

tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))

for destination in data:
    print(f"Getting flights for {destination}")
    flights = flight_search.check_flights(
        ORIGIN,
        destination["iataCode"],
        tomorrow.strftime("%Y-%m-%d"),
        six_month_from_today.strftime("%Y-%m-%d"),
        destination["lowestPrice"]
    )

#========== Notification ==========
noti = NotificationManager()
#noti.send("Test message")
