import json

def process_machines():
    data = [
        {"Machine ID": "M1", "Plant Name": "Plant A", "Operating Hours": 200, "Downtime": 20, "Energy Consumption": 1500, "Units Produced": 4000, "Maintenance Cost": 1200},
        {"Machine ID": "M2", "Plant Name": "Plant B", "Operating Hours": 180, "Downtime": 50, "Energy Consumption": 1200, "Units Produced": 2000, "Maintenance Cost": 2500}
    ]
    
    report = []
    for m in data:
        effective_hours = max(1, m["Operating Hours"] - m["Downtime"])
        efficiency = m["Units Produced"] / effective_hours
        cost_per_unit = m["Maintenance Cost"] / max(1, m["Units Produced"])
        
        m["Efficiency"] = round(efficiency, 2)
        m["Cost Per Unit"] = round(cost_per_unit, 2)
        report.append(m)
        
    report.sort(key=lambda x: x["Efficiency"], reverse=True)
    
    print("\n--- Top Machine ---")
    print(f"Most Efficient: {report[0]['Machine ID']} ({report[0]['Efficiency']} units/hr)")
    
    with open("maintenance_report.json", "w") as f:
        json.dump(report, f, indent=2)
    print("\nMaintenance report saved and completed successfully.")

if __name__ == "__main__":
    process_machines()