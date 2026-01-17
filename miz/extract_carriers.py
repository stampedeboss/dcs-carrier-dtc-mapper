import re

def _cvn(name):
    m = re.search(r"CVN[- ]?(\d+)", name)
    return int(m.group(1)) if m else None

def extract_blue_carriers(mission):
    carriers = []
    blue = mission["coalitions"]["blue"]

    for country in blue["country"].values():
        for group in country.get("ship", {}).values():
            for unit in group["units"]:
                cvn = _cvn(unit["name"])
                if not cvn:
                    continue
                carriers.append({
                    "name": unit["name"],
                    "cvn": cvn,
                    "radio": unit["radioSet"]["radio"][0]["frequency"]
                })
    return carriers
