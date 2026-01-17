import json
import copy

def load_dtc(path):
    with open(path) as f:
        return json.load(f)

def clone_dtc(dtc):
    return copy.deepcopy(dtc)

def set_comm(dtc, comm, freq, name):
    slot = dtc["slots"]["20"][comm]
    slot["freq"] = freq
    slot["name"] = name

def save_dtc(dtc, path):
    with open(path, "w") as f:
        json.dump(dtc, f, indent=2)
