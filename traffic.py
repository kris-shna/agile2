import json

def analyze_traffic():
    # Sample data for traffic sensors
    sensors = [
        {"Junction ID": "J1", "Vehicle Count": 1200, "Average Speed": 25, "Accident Count": 2, "Signal Delay": 45, "Pollution Index": 85, "Peak Hour Traffic": True},
        {"Junction ID": "J2", "Vehicle Count": 500, "Average Speed": 60, "Accident Count": 0, "Signal Delay": 10, "Pollution Index": 40, "Peak Hour Traffic": False},
        {"Junction ID": "J3", "Vehicle Count": 1500, "Average Speed": 15, "Accident Count": 4, "Signal Delay": 60, "Pollution Index": 95, "Peak Hour Traffic": True},
        {"Junction ID": "J4", "Vehicle Count": 800, "Average Speed": 40, "Accident Count": 1, "Signal Delay": 25, "Pollution Index": 60, "Peak Hour Traffic": False},
        {"Junction ID": "J5", "Vehicle Count": 1100, "Average Speed": 30, "Accident Count": 3, "Signal Delay": 50, "Pollution Index": 88, "Peak Hour Traffic": True}
    ]
    
    alerts = []
    for s in sensors:
        # 1. Calculate congestion score
        speed = max(1, s["Average Speed"]) # Prevent division by zero
        congestion = (s["Vehicle Count"] * s["Signal Delay"]) / speed
        s["Congestion Score"] = round(congestion, 2)
        
        # Generate traffic alerts (Requirement 7)
        if s["Accident Count"] > 2:
            alerts.append(f"Alert: High accident zone at {s['Junction ID']}")
        if s["Pollution Index"] > 80:
            alerts.append(f"Alert: Heavy pollution at {s['Junction ID']}")

    # 2 & 9. Sort / Rank junctions by Congestion Score descending
    sensors.sort(key=lambda x: x["Congestion Score"], reverse=True)
    
    # 5. Calculate city average congestion
    total_congestion = sum(s["Congestion Score"] for s in sensors)
    avg_congestion = round(total_congestion / len(sensors), 2)
    
    # 6. Find the busiest junction
    busiest = sensors[0]
    
    # 10. Display top 5 congestion points
    print("\n--- Top 5 Congestion Points ---")
    for i, s in enumerate(sensors[:5], 1):
        print(f"{i}. Junction {s['Junction ID']} - Congestion Score: {s['Congestion Score']}")
        
    print(f"\nCity Average Congestion: {avg_congestion}")
    print(f"Busiest Junction: {busiest['Junction ID']} (Vehicles: {busiest['Vehicle Count']})")
    
    # 8. Save alerts into a file
    with open("traffic_alerts.json", "w") as f:
        json.dump(alerts, f, indent=2)
    print("\nTraffic alerts saved to 'traffic_alerts.json'. Program executed successfully.")

if __name__ == "__main__":
    analyze_traffic()