import json
import os

def save_cache(source_path, carriers):
    base = os.path.splitext(os.path.basename(source_path))[0]
    out = f"{base}_extracted_carriers.json"

    with open(out, "w") as f:
        json.dump({
            "source": source_path,
            "coalition": "blue",
            "carriers": carriers
        }, f, indent=2)

    return out
