"""
Adds to show_comedians_table.
"""

from comediem.database.backfill.execute_commands import *

def add_to_show_comedians_table(mycursor, db, s):
    print("Entering add_to_shows_comedians_table()")
    # Should have confidence that all will fetch correctly
    # Fetch venue_id (could have two shows at same time in clubs) 
    # sql_name = s.name.replace("'", "''")
    sql_venue = s.venue.replace("'", "''")
    sql_neighborhood = s.neighborhood.replace("'", "''")

    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{sql_venue}%' AND neighborhood LIKE '%{sql_neighborhood}%' AND room = '{s.room}';"
    target_venue_id = execute_fetchone(mycursor, sql)[0]

    # Fetch show_id
    # sql = f"SELECT * FROM shows_table WHERE name LIKE '%{sql_name}%' AND dt = '{s.datetime_}' and venue_id = {target_venue_id};" # s.name isn't robust
    sql = f"SELECT * FROM shows_table WHERE dt = '{s.datetime_}' AND venue_id = {target_venue_id};"
    target_show_id = execute_fetchone(mycursor, sql)[0]

    # Adds show_comedians entry
    for c in s.lineup:
        # Fetch comedian_id
        full_name = c.title()
        first_name, last_name = full_name.split()[0], " ".join(full_name.split()[1:])
        sql_fn, sql_ln = first_name.replace("'","''"), last_name.replace("'", "''")
        if sql_ln == "": # (ie. Godfrey, Trixx)
            sql = f"SELECT * FROM comedians_table WHERE first_name REGEXP '{sql_fn}' AND last_name = '';"
        else:
            sql = f"SELECT * FROM comedians_table WHERE first_name REGEXP '{sql_fn}' AND last_name REGEXP '{sql_ln}';"
        target_comedian_id = execute_fetchone(mycursor, sql)[0]

        # Add show_comedian pair if not present
        sql = f"SELECT COUNT(*) FROM show_comedians_table WHERE (s_id, c_id) = ({target_show_id},{target_comedian_id});"
        count = execute_fetchone(mycursor, sql)[0]
        if count == 1: 
            print("(ATTN): Show-comedian pair already found. Continuing.")
            continue
        # New show-comedian pair
        sql = f"INSERT INTO show_comedians_table (s_id, c_id) VALUES ({target_show_id},{target_comedian_id});"
        execute_commit(mycursor, db, sql)
    return