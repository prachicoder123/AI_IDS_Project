import pandas as pd
from alerts import save_alert

CSV_FILE = "data/traffic.csv"

def detect_attacks():

    try:

        df = pd.read_csv(CSV_FILE)

        alerts = []

        source_counts = df["source_ip"].value_counts()

        for ip, count in source_counts.items():

            if count > 20:

                msg = (
                    f"Possible DDoS detected from "
                    f"{ip} ({count} packets)"
                )

                alerts.append(msg)
                save_alert(msg)

        destination_counts = (
            df["destination_ip"]
            .value_counts()
        )

        for ip, count in destination_counts.items():

            if count > 20:

                msg = (
                    f"High traffic to "
                    f"{ip} ({count} packets)"
                )

                alerts.append(msg)
                save_alert(msg)

        return alerts

    except Exception as e:

        print(e)

        return []