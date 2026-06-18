import pandas as pd

def predict_traffic():

    try:
        df = pd.read_csv("data/traffic.csv")

        if df.empty:
            return "No traffic data available"

        latest_packet = df.iloc[-1]

        packet_length = latest_packet["packet_length"]
        protocol = latest_packet["protocol"]

        # Simple AI-like detection logic for live traffic
        if packet_length > 1000:
            return "⚠ Suspicious Traffic Detected"

        elif protocol == 17 and packet_length > 500:
            return "⚠ Possible UDP Flood Detected"

        else:
            return "✅ Normal Traffic"

    except FileNotFoundError:
        return "Traffic file not found"

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    print(predict_traffic())