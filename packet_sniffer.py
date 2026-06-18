from scapy.all import sniff, IP
import csv
import os
from datetime import datetime

CSV_FILE = "data/traffic.csv"

# Change this after we identify your active interface
INTERFACE = None
# Example:
# INTERFACE = "Wi-Fi"

def create_csv():
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "timestamp",
                "source_ip",
                "destination_ip",
                "protocol",
                "packet_length"
            ])

def process_packet(packet):
    try:
        if IP in packet:
            source_ip = packet[IP].src
            destination_ip = packet[IP].dst
            protocol = packet[IP].proto
            packet_length = len(packet)

            with open(CSV_FILE, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    datetime.now(),
                    source_ip,
                    destination_ip,
                    protocol,
                    packet_length
                ])

            print(
                f"{source_ip} -> {destination_ip} | "
                f"Protocol:{protocol}"
            )

    except Exception as e:
        print("Error:", e)

def start_capture():
    create_csv()

    print("Packet Capture Started...")
    print("Press CTRL + C to stop\n")

    if INTERFACE:
        sniff(
            iface=INTERFACE,
            prn=process_packet,
            store=False
        )
    else:
        sniff(
            prn=process_packet,
            store=False
        )

if __name__ == "__main__":
    start_capture()