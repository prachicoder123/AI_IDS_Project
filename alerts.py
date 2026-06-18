import csv
import os
from datetime import datetime

ALERT_FILE = "data/alerts.csv"

def create_alert_file():

    if not os.path.exists(ALERT_FILE):

        with open(ALERT_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "timestamp",
                "alert"
            ])

def save_alert(alert_message):

    create_alert_file()

    with open(ALERT_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            alert_message
        ])