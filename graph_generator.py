import pandas as pd
import matplotlib.pyplot as plt

def generate_protocol_graph():

    df = pd.read_csv("data/traffic.csv")

    protocol_counts = df["protocol"].value_counts()

    plt.figure(figsize=(6,6))

    plt.pie(
        protocol_counts,
        labels=protocol_counts.index,
        autopct="%1.1f%%"
    )

    plt.title("Protocol Distribution")

    plt.savefig("static/protocol_chart.png")

    plt.close()