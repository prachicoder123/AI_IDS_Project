import pandas as pd

CSV_FILE = "data/traffic.csv"

def get_statistics():

    try:
        df = pd.read_csv(CSV_FILE)

        total_packets = len(df)

        protocol_count = (
            df["protocol"]
            .value_counts()
            .to_dict()
        )

        top_sources = (
            df["source_ip"]
            .value_counts()
            .head(5)
            .to_dict()
        )

        top_destinations = (
            df["destination_ip"]
            .value_counts()
            .head(5)
            .to_dict()
        )

        return {
            "total_packets": total_packets,
            "protocol_count": protocol_count,
            "top_sources": top_sources,
            "top_destinations": top_destinations
        }

    except Exception as e:

        print("Error:", e)

        return {
            "total_packets": 0,
            "protocol_count": {},
            "top_sources": {},
            "top_destinations": {}
        }