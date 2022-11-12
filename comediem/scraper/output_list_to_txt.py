"""
Takes input list and outputs .txt file
Last worked on: 09/16/2022
"""

# Function
def write(list_: list(), path: str):
    f = open(path, "w+")
    for show in list_: # Writes to output txt
        f.write(str(show))
    f.close() # Imperative after opening file
    print("Success. Daily output txt file created.")
    return