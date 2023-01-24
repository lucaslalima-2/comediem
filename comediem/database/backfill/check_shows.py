"""
Checks to see if show exists in database already.
Uses datetime & venue id to corroborate.
"""

# Imported Libraries
from comediem.database.backfill.levenshtein_algorithms import *

def check_show(mycursor, db, s):
    print("Entering check_show()")
    print(f"Checking show: {s.name}, {s.venue}")

    # Store roboust values
    v = levenshtein_venue(mycursor, db, s, threshold=10)
    dt = s.datetime_
    lineup = s.lineup

    # Cross-ref comedians in db
    for c in lineup:
        # Search for show id with those values
        sql = f"SELECT first_name, last_name FROM shows_table \
            INNER JOIN venues_table \
            ON shows_table.venue_id = venues_table.id \
            INNER JOIN show_comedians_table \
            INNER JOIN comedians_table \
            ON comedians_table.id = show_comedians_table.c_id \
            WHERE show_comedians_table.s_id = shows_table.id \
            AND venues_table.name = '{v}' \
            AND shows_table.dt = '{dt}';"
        result = execute_fetchall(mycursor, sql)

        # Checks if show was found

        # Show found, cross-ref lineup
        fetched_lineup = [ " ".join(x[:]).upper() for x in result]
        if c.upper() in fetched_lineup:
            print(f"Comedian found in {s.name}, {dt}: {c}")
        else: # Comedian was added manually during post generation
            print(f"Comedian not found: {c}")
            sql = f"SELECT shows_table.id FROM shows_table \
                INNER JOIN venues_table \
                ON shows_table.venue_id = venues_table.id \
                WHERE venues_table.name = '{v}' \
                AND shows_table.dt = '{dt}';"
            show_id = execute_fetchone(mycursor, sql)[0]
            print(f"Adding comedian to show: {c}")
            exit()

        # Show added manually during gen process
    return