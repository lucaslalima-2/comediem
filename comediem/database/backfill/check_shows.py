"""
Checks to see if show exists in database already.
Uses datetime & venue id to corroborate.

40.75736525592473, -73.99269097670309
"""

# Imported Libraries
from comediem.database.backfill.levenshtein_algorithms import *
from comediem.database.backfill.add_comedians import *
from comediem.database.backfill.add_show_comedians import *
from comediem.database.backfill.add_venues import *
from comediem.database.backfill.levenshtein_algorithms import *

def check_show(mycursor, db, s):
    print("Entering check_show()")
    print(f"Checking show: {s.name}, {s.venue}, {s.room}")

    # Store roboust values
    v = levenshtein_venue(mycursor, db, s, threshold=3)
    sql_v = v.replace("'", "''")
    dt = s.datetime_

    # Search for show id with those values
    sql = f"SELECT first_name, last_name FROM shows_table \
        INNER JOIN venues_table \
        ON shows_table.venue_id = venues_table.id \
        INNER JOIN show_comedians_table \
        INNER JOIN comedians_table \
        ON comedians_table.id = show_comedians_table.c_id \
        WHERE show_comedians_table.s_id = shows_table.id \
        AND venues_table.name = '{sql_v}' \
        AND shows_table.dt = '{dt}' \
        AND venues_table.room = '{s.room}';"
    result = execute_fetchall(mycursor, sql)

    # Show found
    if result:        
        # Fetch lineup in database, cross-ref w/ generation lineup
        db_lineup = [" ".join(x[:]).strip().upper() for x in result]
        print(f"DATABASE LINEUP: {db_lineup}")
        lineup = [x.strip() for x in levenshtein_lineup(mycursor, db, s, threshold=3)] # Levenshtein algorithm on lineup
        print(f"JSON LINEUP: {lineup}")
        for c in lineup:
            if c.upper() in db_lineup:
                print(f"Comedian found in {s.name}, {dt}: {c}")
            else: # Comedian was added manually during post generation
                print(f"Comedian not found: {c}")
                print(f"Rerunning add* procs: ")
                add_to_venues_table(mycursor, db, s) # Add venue
                add_to_comedians_table(mycursor, db, s)
                add_to_show_comedians_table(mycursor, db, s)
        return True
    else: # Show added manually during gen process
        return False