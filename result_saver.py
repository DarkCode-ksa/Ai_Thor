import json
from datetime import datetime

def save_results(results, filename="simulation_results.json"):
    payload = {"generated_at": datetime.utcnow().isoformat() + "Z", "results": results}
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
