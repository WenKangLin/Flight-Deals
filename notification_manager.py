from twilio.rest import Client
import os
import dotenv

dotenv.load_dotenv(".venv/.env")
class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.client = Client(os.environ['TWILIO_SID'], os.environ['TWILIO_AUTH_TOKEN'])
        self.twilio_number = os.environ['TWILIO_NUMBER']
        self.my_number = os.environ['MY_NUMBER']

    def send(self, message):
        message = self.client.messages.create(
            from_=self.twilio_number,
            body=message,
            to=self.my_number
        )
        print(message.sid)