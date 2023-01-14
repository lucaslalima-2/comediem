"""
Adds to show_comedians_table.
"""

from comediem.database.backfill.execute_commands import *

def add_to_show_comedians_table(mycursor, db, s):
    print("Entering add_to_shows_comedians_table()")
    # Should have confidence that all will fetch correctly
    # Fetch venue_id (could have two shows at same time in clubs) 
    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{s.venue}%' AND neighborhood LIKE '%{s.neighborhood}%' AND room = '{s.room}';"
    target_venue_id = execute_fetchone(mycursor, sql)[0]

    # Fetch show_id
    sql = f"SELECT * FROM shows_table WHERE name LIKE '%{s.name}%' AND dt = '{s.datetime_}' and venue_id = {target_venue_id};"
    target_show_id = execute_fetchone(mycursor, sql)[0]

    # Adds show_comedians entry
    for c in s.lineup:
        # Fetch comedian_id
        full_name = c.title()
        # first_name, last_name = full_name.split()[0].replace("'","''"), " ".join(full_name.split()[1:]).replace("'", "''")
        # sql = f"SELECT * FROM comedians_table WHERE first_name = '{first_name}' AND last_name = '{last_name}';"
        first_name, last_name = full_name.split()[0].replace("'","?"), " ".join(full_name.split()[1:]).replace("'", "?")
        sql = f"SELECT * FROM comedians_table WHERE first_name REGEXP '{first_name}' AND last_name REGEXP '{last_name}';"
        target_comedian_id = execute_fetchone(mycursor, sql)[0]
        # Add show_comedian pair
        sql = f"INSERT INTO show_comedians_table (s_id, c_id) VALUES ({target_show_id},{target_comedian_id});"
        execute_commit(mycursor, db, sql)
    return