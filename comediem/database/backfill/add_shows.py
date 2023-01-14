"""
Following functions adds to shows_table in comediem mysql database.
"""

from comediem.database.backfill.execute_commands import *

# Function
def add_to_shows_table(mycursor, db, s):
    print("Entering add_to_shows_table()")
    response = None
    while True:
        print(s.audit_show_data())
        response = input("Update show fields => 'update <parm> <val>' ; [ENTER] for continue: ")
        if "update" in response.lower():
            parm, new_val = response.split()[1], " ".join(response.split()[2:])
            s.update(parm, new_val)
            if parm == "lineup": s.lineup = [x.replace("'", "''") for x in s.lineup]
            if parm == "venue": s.venue = s.venue.replace("'", "''")
        if not response: break # Simply hit ENTER
    # Fetches venue_id
    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{s.venue}%' AND room = '{s.room}' and neighborhood LIKE '%{s.neighborhood}%';"
    result_venue_id = execute_fetchone(mycursor, sql)[0]
    # Add to shows_table
    sql = f"INSERT INTO shows_table (name, dt, venue_id, price, comment, promo, tickets_link, two_drink_min, album_recording, and_more, sold_out, headliner, hosted_by, favorite_show) VALUES ('{s.name}', '{s.datetime_}', {result_venue_id}, {s.price}, '{s.comment}', '{s.promo}', '{s.tickets_link}', {s.two_drink_min}, {s.album_recording}, {s.and_more}, {s.sold_out}, {s.headliner}, {s.hosted_by}, {s.favorite_show});"
    execute_commit(mycursor, db, sql)
    return