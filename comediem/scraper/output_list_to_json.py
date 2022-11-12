"""
Takes input list and outputs .json file
Last worked on: 09/15/2022
"""

# Imported libraries
import json
import comediem.scraper.json_serial as json_serial

# Write function
def write(list_: list(), path: str() ):
    json_string = json.dumps([o.__dict__ for o in list_], indent=3, default=json_serial.serialize)
    with open(path, "w+") as output: output.write(json_string)
    print(f"Output JSON file created here: {path}")
    return