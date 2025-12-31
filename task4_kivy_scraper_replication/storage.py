from datetime import datetime

FILE_NAME = "task4_weather.txt"

def save_records(records: list):
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"\n=== Weather Snapshot {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===\n")

        for r in records:
            f.write(f"City: {r['city'].capitalize()}\n")
            f.write(f"Source: {r['source']}\n")
            f.write(f"Timestamp: {r['timestamp']}\n")

            if "error" in r:
                f.write("Status: FAILED\n")
                f.write(f"Reason: {r['error']}\n")
            else:
                f.write("Status: SUCCESS\n")
                f.write(f"Temperature: {r['temperature']}\n")
                f.write(f"Condition: {r['condition']}\n")

            f.write("-" * 60 + "\n")
