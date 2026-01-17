# DCS Carrier DTC Mapper (MVP)

Minimal tool to map BLUE carrier radios from a DCS mission
into Slot 20 COMM1 / COMM2 of an existing F/A-18C DTC file.

## Behavior
- All radios are extracted and saved to JSON
- Only carriers have automatic Slot 20 logic
- Non-carrier radios are manual only
- Non-COMM avionics are never modified

## Slot 20 Rules
- 1 carrier → duplicated
- 2 carriers → ordered (CVN-59 always right)
- >2 carriers → manual assignment

## Run
python app.py
