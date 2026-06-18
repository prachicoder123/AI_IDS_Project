from traffic_analyzer import get_statistics

stats = get_statistics()

print("\nNETWORK STATISTICS\n")

print("Total Packets:")
print(stats["total_packets"])

print("\nProtocols:")
print(stats["protocol_count"])

print("\nTop Source IPs:")
print(stats["top_sources"])

print("\nTop Destination IPs:")
print(stats["top_destinations"])