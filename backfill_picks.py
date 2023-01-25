"""
The following script is meant to be run once to backfill MySql Database with
data from a target library.

The data is expected to be in json format and run from the top-most directory to import
load_json functions properly.

Thinking: At the creation of daily posts, picks may have been introduced, edited, or deleted.
We need to catch those that were manually handled.

Proccess:
Check if show is already in database using most robust information
    - datetime
    - venue_id

Check if length of comedians is the same as show_comedians_table count with using show id (s_id)
    if true: no new comedians to add
    else: check if (s_id, c_id) already exists
        if true: continue
        else: add  
"""

# Imported libraries
import argparse, os
import mysql.connector
from comediem.scraper.load_json import *
from comediem.database.backfill.execute_commands import *
from comediem.database.backfill.check_shows import *
from comediem.database.backfill.groom_shows import *
from comediem.database.backfill.skip_shows import *
from comediem.database.backfill.add_shows import *
from comediem.database.backfill.add_venues import *
from comediem.database.backfill.add_comedians import *
from comediem.database.backfill.add_show_comedians import *
from comediem.database.backfill.levenshtein_algorithms import *

# Global variables
acceptable_responses = ["y","n","x"]

# Main function
def main(dirpath):
    # Make connection to database
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="password",
        database="comediem"
    )
    
    # Cursor for MySql commands
    mycursor = db.cursor(buffered=True)

    # Sorted dir files
    list_of_files = sorted(os.listdir(dirpath))
    
    # Exemptions
    files_to_skip = set()
    with open("backfill_picks_completed.txt", "r") as bfc:
        for line in bfc:
            files_to_skip.add(line.strip())
    exemptions = {"DS_Store", "test"}

    response = None

    # Opens each file in entered dir
    for filename in list_of_files:
        # Skip exceptions
        if any(x in filename for x in exemptions) or filename in files_to_skip:
            continue

        # Query user to continue
        print(f"Entering: {filename}")
        while response not in acceptable_responses:
            response = input(f"[y] cross-reference shows from: {filename}; [n] for next file, [x] to exit: ")
        if response=="n": continue
        if response=="x": exit()

        # Opens targeted file
        with open(dirpath+filename, "r"):
            shows = load(dirpath+filename) # Loads json shows
            for s in shows: # Iterates over each show 
                s = groom(s) # Groom shows, does not touch lineup
                show_exists = check_show(mycursor, db, s)
                if not show_exists:
                    if skip_show(mycursor, db, s): continue # skips if skip_show=True
                    add_to_venues_table(mycursor, db, s) # Add venue
                    add_to_shows_table(mycursor, db, s) # Add show
                    s.lineup = levenshtein_lineup(mycursor, db, s, threshold=3) # Levenshtein algorithm on lineup
                    add_to_comedians_table(mycursor, db, s) # Adds comedians from show
                    add_to_show_comedians_table(mycursor, db, s) # Adds to show_comedians_table
        
        # Adds filename to backfill_picks_completed.txt file
        with open("backfill_picks_completed.txt", "a") as myfile: myfile.write("\n"+filename)
    return

# Anchor
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-dir", help="Path to directory with pick jsons to backfill", required=True)
    args = parser.parse_args()

    # Groom entered dir
    if not args.dir[-1] == "/": d = args.dir + "/"
    else: d = args.dir

    # Enter backfill main
    main(d)