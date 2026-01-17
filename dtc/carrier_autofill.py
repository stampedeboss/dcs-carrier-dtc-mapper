def autofill(dtc, carriers):
    if len(carriers) == 1:
        _apply(dtc, "COMM1", carriers[0])
        _apply(dtc, "COMM2", carriers[0])

    elif len(carriers) == 2:
        if any(c["cvn"] == 59 for c in carriers):
            right = next(c for c in carriers if c["cvn"] == 59)
            left = next(c for c in carriers if c["cvn"] != 59)
        else:
            carriers = sorted(carriers, key=lambda c: c["cvn"])
            left, right = carriers

        _apply(dtc, "COMM1", left)
        _apply(dtc, "COMM2", right)

def _apply(dtc, comm, carrier):
    dtc["slots"]["20"][comm]["freq"] = carrier["radio"]
    dtc["slots"]["20"][comm]["name"] = carrier["name"]
