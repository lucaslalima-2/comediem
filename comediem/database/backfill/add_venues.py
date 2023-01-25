"""
Funtion that helps add venues to mysql database
"""

from comediem.database.backfill.execute_commands import *

"""
40.75141356798155, -73.97787069999998
"""

# Function
def add_to_venues_table(mycursor, db, s):
    print("Entering add_to_venues_table()")
    # Check to see if venue is in database
    sql_venue = s.venue.replace("'", "''")
    sql_neighborhood = s.neighborhood.replace("'","''") if s.neighborhood else None
    # sql_address = s.address.replace("'","''")

    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{sql_venue}%' AND neighborhood LIKE '%{sql_neighborhood}%' AND room = '{s.room}' ;"
    result = execute_fetchone(mycursor, sql)
    # Venue accounted for
    if result: 
        print("Venue found!")
        return
    # Venue not accounted for
    print(f"Trying to add: {s.venue}, {s.neighborhood}, {s.room}")
    
    # Checks for similar venues, maybe misspelled
    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{sql_venue}%' OR address = '{sql_venue}';"
    result = execute_fetchall(mycursor, sql)
    for x in result: print(x)
    while True:
        response = input("Do we want to add venue to the database [y/n]: ")
        if response == "n": 
            response = input("Search venue-name to use, enter venue_id, or [ENTER] to skip: ")
            if bool(response) == False: continue
            elif response.isnumeric():
                sql = f"SELECT * FROM venues_table WHERE id = {response};"
                result = execute_fetchone(mycursor, sql)
                s.venue = result[1] # Updates show venue
                s.neighborhood = result[3] # Updates show neighborhood
                s.room = result[4] # Updates show room
                return
            elif all(x.isalpha() or x.isspace() or x=="." for x in response): # Search feature
                sql = f"SELECT * FROM venues_table WHERE name REGEXP '{response}' ;"
                for x in execute_fetchall(mycursor, sql): print(x)
            else: 
                print("Unexpected input type.")
                continue #catch-case
        if response == "y": break
    
    # User wants to add venue
    while True:
        print(s.audit_venue_data())
        response = input("Update venue fields => 'update <parm> <val>' ; [ENTER] for continue: ")
        if "update" in response.lower():
            parm, new_val = response.split()[1], " ".join(response.split()[2:])
            s.update(parm, new_val)
            if parm == "venue":
                s.venue = new_val
        if not response: break
    
    # Build venue
    sql_venue = s.venue.replace("'", "''")
    sql_address = input("Enter venue address: ").replace("'", "''")
    sql_neighborhood = s.neighborhood.replace("'","''") if s.neighborhood is not None else input("Enter venue neighborhood: ")
    room = s.room if s.room is not None else input("Enter venue room: ")
    lat = input("Enter venue latitude: ")
    lon = input("Enter venue longitude: ")
    sql = f"INSERT INTO venues_table (name, address, neighborhood, room, latitude, longitude) VALUES ('{sql_venue}', '{sql_address}', '{sql_neighborhood}', '{room}', {lat}, {lon});"
    execute_commit(mycursor, db, sql)
    return
