"""
The following script is meant to be run once to backfill MySql Database with
data from a target library.

The data is expected to be in json format and run from the top-most directory to import
load_json functions properly.
"""

# Imported libraries
import argparse, os
import mysql.connector
from comediem.scraper.load_json import *

# Global variables
acceptable_responses = ["y", "n", "x"]

# Useful, quick functions --- MySQL executes + fetches
def execute_fetchall(mycursor, sql):
    print(f"Executing: {sql}")
    mycursor.execute(sql)
    return mycursor.fetchall()

def execute_fetchone(mycursor, sql):
    print(f"Executing: {sql}")
    x = mycursor.execute(sql)
    return mycursor.fetchone()

def execute_commit(mycursor, db, sql):
    print(f"Executing: {sql}")
    mycursor.execute(f"{sql}")
    db.commit()
    return

#####
# Determines if show should be put in database
#####
def vet_show(mycursor, db, s):
    # If no lineup, else check to see if show is accounted for
    if len(s.lineup)==0: return True
    # If lineup 
    sql = f"SELECT * FROM shows_table WHERE name = '{s.name}' AND dt = '{s.datetime_}';"
    result = execute_fetchone(mycursor, sql)
    if result: # Show exists in database
        print("Show already found!")
        return True
    else: # Doesn't exist in database
        print("Show not found.")
        print(s.audit_show_data())
        while True:
            response = input("Do you want to add show [y/n]: ")
            if response == "y": return False
            if response == "n": return True
    return False

#####
# Venues_Table Section
#####
def add_to_venues_table(mycursor, db, s):
    # Check to see if venue is in database
    sql = f"SELECT * FROM venues_table WHERE name = '{s.venue}' AND neighborhood = '{s.neighborhood}' AND room = '{s.room}' ;"
    result = execute_fetchone(mycursor, sql)
    # Venue accounted for
    if result: 
        print("Venue found!")
        return
    # Venue not accounted for
    print(f"Trying to add: {s.venue}, {s.neighborhood}, {s.room}")
    # Checks for similar venues, maybe misspelled
    sql = f"SELECT * FROM venues_table WHERE name = '{s.venue}' OR address = '{s.address}';"
    print(execute_fetchall(mycursor, sql))
    response = input("Do we want to add venue to the database [y/n]: ")
    if response == "n": return
    # User wants to add venue
    while True:
        print(s.audit_venue_data())
        response = input("Update venue fields => 'update <parm> <val>' ; 'x' for continue: ")
        if "update" in response.lower():
            parm, new_val = response.split()[1], " ".join(response.split()[2:])
            s.update(parm, new_val)
        if reponse == "x": break
    # Build venue
    address = input("Enter venue address: ")
    neighborhood = s.neighborhood if s.neighborhood is not None else input("Enter venue neighborhood: ")
    room = s.room if s.room is not None else input("Enter venue room: ")
    lat = input("Enter venue latitude: ")
    lon = input("Enter venue longitude: ")
    sql = f"INSERT INTO venues_table (name, address, neighborhood, room, latitude, longitude) VALUES ('{s.venue}', '{address}', '{neighborhood}', '{room}', {lat}, {lon});"
    execute_commit(mycursor, db, sql)
    return

#####
# Shows_Table Section
#####
def add_to_shows_table(mycursor, db, s):
    response = None
    while True:
        print(s.audit_show_data())
        response = input("Update show fields => 'update <parm> <val>' ; 'x' for continue: ")
        if "update" in response.lower():
            parm, new_val = response.split()[1], " ".join(response.split()[2:])
            s.update(parm, new_val)
        if response == "x": break # Simply hit ENTER
    # Grooms show price so it can be added correctly
    if s.price == None: s.price = 0
    # Fetches venue_id
    sql = f"SELECT * FROM venues_table WHERE name = '{s.venue}' AND room = '{s.room}' and neighborhood = '{s.neighborhood}';"
    result_venue_id = execute_fetchone(mycursor, sql)[0]
    # Add to shows_table
    sql = f"INSERT INTO shows_table (name, dt, venue_id, price, comment, promo, tickets_link, two_drink_min, album_recording, and_more, sold_out, headliner, hosted_by, favorite_show) VALUES ('{s.name}', '{s.datetime_}', {result_venue_id}, {s.price}, '{s.comment}', '{s.promo}', '{s.tickets_link}', {s.two_drink_min}, {s.album_recording}, {s.and_more}, {s.sold_out}, {s.headliner}, {s.hosted_by}, {s.favorite_show});"
    execute_commit(mycursor, db, sql)
    return

#####
# Comedians_Table Section
#####
def add_to_comedians_table(mycursor, db, s):
    # Stores any name changes
    new_lineup, name_changes = list(), dict()
    # Iterates over lineup
    for c in s.lineup:
        # Found comedian by json name
        full_name= c.title()
        first_name, last_name = full_name.split()[0], " ".join(full_name.split()[1:])
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{first_name}' AND last_name = '{last_name}';"
        result = execute_fetchone(mycursor, sql)
        if result:
            print("Comedian found!")
            return
        # Check if json name is close to anyhting in database
        sql = f"SELECT * FROM comedians_table WHERE first_name LIKE '{first_name}' OR last_name LIKE '{last_name}';"
        result = execute_fetchall(mycursor, sql)
        if result:
            print(result)
            response = input(f"Is comedian {full_name}  already in database [y/n]: ")
            if response == "y": return
        # Comedian must be new, asks user to add
        response = input(f"Want to add comedian to the database: {full_name} [y/n]: ")
        if response == "y": 
            entered_name = input("Enter comedian name for database [ENTER to add proposed name]: ")
            if entered_name: 
                name_changes[full_name] = entered_name # For later, we update the s.lineup 
            else:
                entered_name = full_name # User hit [ENTER]
        # Adds comedian to database
        first_name = entered_name.split()[0]
        last_name = " ".join(entered_name.split()[1:])
        # Checks if entered name already in comedians
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{first_name}' AND last_name = '{last_name}';"
        result = execute_fetchone(mycursor, sql)
        if result:
            print("Entered comedian found.")
            return
        sql = f"INSERT INTO comedians_table (first_name, last_name) VALUES ('{first_name}', '{last_name}');"
        execute_commit(mycursor, db, sql)
    # Updating show's lineup with new comedian changes (ie. fixes misspellings)
    for c in s.lineup:
        if c in name_changes: new_lineup.append(name_changes[c])
        else: new_lineup.append(c)
    s.update("lineup", new_lineup)
    return

#####
# Shows_Comedians Table Section
#####
def add_to_show_comedians_table(mycursor, db, s):
    # Should have confidence that all will fetch correctly
    # Fetch venue_id (could have two shows at same time in clubs) 
    sql = f"SELECT * FROM venues_table WHERE name = '{s.venue}' AND room = '{s.room}';"
    target_venue_id = execute_fetchone(mycursor, sql)[0]

    # Fetch show_id
    sql = f"SELECT * FROM shows_table WHERE name = '{s.name}' AND dt = '{s.datetime_}' and venue_id = '{target_venue_id};"
    target_show_id = execute_fetchone(mycursor, sql)[0]

    # Adds show_comedians entry
    for c in s.lineup:
        # Fetch comedian_id
        full_name = c.title()
        first_name, last_name = full_name.split()[0], full_name.split()[1:]
        sql = f"SELECT * FROM coemdians_table WHERE first_name = '{first_name}' AND last_name = {last_name};"
        target_comedian_id = execute_fetchone(mycursor, sql)[0]
        # Add show_comedian pair
        sql = f"INSERT INTO show_comedians_table (s_id, c_id) VALUES ({target_show_id},{target_comedian_id});"
        execute_commit(mycursor, db, sql)
    return

#####
# Main function
#####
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

    # Sorted directory
    list_of_files = sorted(os.listdir(dirpath))
    
    # Exemptions
    exemptions = ["DS_Store", "test"]

    # Opens each file in entered dir
    for filename in list_of_files:
        if any(x in filename for x in exemptions): continue
        print(f"Entering: {filename}")
        # Query user to continue
        response = None
        while response not in acceptable_responses:
            response = input(f"[y] add shows from: {filename}; [n] for next file, [x] to exit: ")
        if response=="n": continue
        if response=="x": exit()

        # Opens targeted file
        with open(dirpath+filename, "r"):
            shows = load(dirpath+filename) # Loads json shows
            for s in shows: # Iterates over each show      
                # Vet the show
                if vet_show(mycursor, db, s): # returns skippable = True or False
                    print("Skipping show.")
                    continue
                add_to_venues_table(mycursor, db, s) # Add venue
                add_to_shows_table(mycursor, db, s) # Add show
                add_to_comedians_table(mycursor, db, s) # Adds comedians from show
                add_to_show_comedians_table(mycursor, db, s) # Adds to show_comedians_table
    return

# Anchor
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-dir", help="Path to directory with jsons to backfill", required=True)
    args = parser.parse_args()

    # Groom entered dir
    if not args.dir[-1] == "/": d = args.dir + "/"
    else: d = args.dir

    # Enter backfill main
    main(d)