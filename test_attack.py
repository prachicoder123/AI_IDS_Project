from attack_detector import detect_attacks

alerts = detect_attacks()

print("\nDETECTED ALERTS\n")

if alerts:

    for alert in alerts:
        print(alert)

else:
    print("No attacks detected")