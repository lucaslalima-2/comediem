"""
The following script is meant to be run once to backfill MySql Database with
data from a target library.

The data is expected to be in json format and run from the top-most directory to import
load_json functions properly.

Last coords handled: 
40.723796987919656, -73.95070713022847
"""

# Imported libraries
import argparse, os, re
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
    mycursor.execute(sql)
    return mycursor.fetchone()

def execute_commit(mycursor, db, sql):
    print(f"Executing: {sql}")
    mycursor.execute(f"{sql}")
    db.commit()
    return

#####
# Grooms shows
#####
venues_shorthand = {
    "LES": "Lower East Side",
    "Wburg": "Williamsburg",
    "Green. Vil.": "Greenwich Village",
    "Gren. Vil.":"Greenwich Village",
    "E. Vil.": "East Village",
    "Bshwk": "Bushwick",
    "Gowanus":"Gowanus"
}

def groom(s):
    print("Entering groom()")

    # Removes white space
    s.venue = s.venue.strip()

    # Broadway Comedy Club
    if "Broadway Comedy Club" in s.venue in s.venue:
        if "Main Room" in s.venue: s.room = "Main"
        if "Red Room" in s.venue: s.room = "Red"
        s.venue = "Broadway Comedy Club"
        s.neighborhood = "Hell's Kitchen"

    # BKLYN Comedy Club
    bklyn = ["Brooklyn Comedy Club", "BKLYN Comedy Club"]
    if any(x in s.venue for x in bklyn):
        s.venue = "BKLYN Comedy Club"
        s.neighborhood = "Williamsburg"
        s.lineup = [x.replace("Host", "") for x in s.lineup]
    
    # Carolines On Broadway
    if "Carolines" in s.venue: s.neighborhood = "Theater District"

    # Comedy Cellar groom
    if "The Comedy Cellar" in s.venue:
        rooms = {
            "MacDougal St":"MacDougal Street",
            "MacDougal Street":"MacDougal Street",
            "Village Underground":"Village Underground",
            "FBPC Lounge": "Fat Black Pussycat Lounge",
            "FBPC Bar": "Fat Black Pussycat Bar",
            "Fat Black Pussycat Lounge": "Fat Black Pussycat Lounge",
            "Fat Black Pussycat Bar": "Fat Black Pussycat Bar",
            "Fat Black Pussycat": "Fat Black Pussycat Lounge"
        }
        if s.name in rooms:
            s.room = rooms[s.name]
            s.name = "The Comedy Cellar"
        if "FBPC" in s.name: s.room = "Fat Black Pussycat Lounge"
        s.neighborhood = "Greenwich Village"

    # The Comedy Shop
    if "The Comedy Shop" in s.venue: s.neighborhood = "Greenwich Village"

    # Comic Strip Live NYC
    cs = ["The Comic Strip", "Comic Strip Live NYC"]
    if any(x in s.venue for x in cs):
        s.venue = "Comic Strip Live NYC"
        s.neighborhood = "Upper East Side"

    # Eastville
    if "Eastville" in s.venue: 
        s.venue = "Eastville Comedy Club"
        s.neighborhood = "Boerum Hill"

    # Greenwich Village Comedy Club
    gv = ["Greenwich Village CC", "Greenwich Vill. CC"]
    if any(x in s.venue for x in gv):
        s.venue = "Greenwich Village Comedy Club"
        s.neighborhood = "Greenwich Village"

    # Gotham Comedy Club
    if "Gotham" in s.venue:
        s.venue = "Gotham Comedy Club"
        s.neighborhood = "Chelsea"
    if "Gotham's All-Stars" in s.name: s.name = "Gotham All-Stars"

    # NYCC
    if "NYCC" in s.venue: s.venue = "New York Comedy Club"
    if "New York Comedy Club" in s.venue:
        if "Midtown" in s.venue or "Midtown" in s.name: s.neighborhood = "Midtown"
        if "East Village" in s.venue or "East Village" in s.name: s.neighborhood = "East Village"
        s.venue = "New York Comedy Club"

    # St. Marks CC
    if re.search("ST.*MARK", s.venue.upper()): 
        s.venue = "St. Marks Comedy Club"
        s.neighborhood = "East Village"

    # Stand Up NY
    if "Stand Up NY" in s.venue: s.neighborhood = "Upper West Side"

    # The Stand
    if "The Stand" in s.venue: s.neighborhood = "Union Square"

    # The Tiny Cupboard
    if "Tiny Cupboard" in s.venue: s.neighborhood = "Bushwick"

    # Westside CC
    ws = ["Westside"]
    if any(x in s.venue for x in ws): 
        s.venue = "West Side Comedy Club"
        s.neighborhood = "Upper West Side"

    # Freelance show two-liners
    if "QED" in s.venue.upper(): s.venue = "Q.E.D."; s.neighborhood = "Astoria"
    if "Pete's Candy Store" in s.venue: s.neighborhood = "Williamsburg"
    if "Penny Jo's" in s.venue: s.neighborhood = "Washington Heights"
    if "Ferns" in s.venue: s.neighborhood = "East Village"
    if "Three Diamond Door" in s.venue: s.neighborhood = "Bushwick"
    if re.search("Juke.*Bar", s.venue): s.venue = "The Juke Bar"; s.neighborhood = "East Village"
    if re.search("Friends.*Lovers", s.venue): s.venue = "Friends And Lovers"; s.neighborhood = "Prospect Heights"
    if re.search("Halyard", s.venue): s.venue = "Halyards"; s.neighborhood = "Gowanus"
    if re.search("Ten Degrees", s.venue): s.venue = "Ten Degrees Bar"
    
    # Grooms prices with value = "Lookup"
    if s.price is None: s.price = 0
    elif isinstance(s.price, float) or isinstance(s.price, int): s.price = str(int(s.price))
    elif isinstance(s.price, list): s.price = s.price[0]
    elif isinstance(s.price, str):
        s.price = s.price.lstrip("$")
        if s.price == "Lookup" or s.price.upper() == "FREE" or s.price == "Donation":
            s.price = 0
    else: pass

    # Grooms lineup
    s.lineup = s.lineup if isinstance(s.lineup, list) else [x for x in list(filter(None, re.split(",", s["lineup"])))]

    # Grooms lineups for last names with apostrophes in them (ie. Ryan O'Toole)
    final_lineup = list()
    for c in s.lineup:
        if "'" in c:
            new_c = c.replace("'", "''")
            final_lineup.append(new_c)
        else: final_lineup.append(c)
    s.update("lineup", final_lineup)

    # Grooms venue for apostrophes in venue, name, neighborhood (ie. Pete's Candy Store)
    if "'" in s.venue: s.venue = s.venue.replace("'","''")
    if "'" in s.name: s.name = s.name.replace("'","''")
    if isinstance(s.neighborhood, str):
        if "'" in s.neighborhood: s.neighborhood = s.neighborhood.replace("'","''")

    # Greps manually inputs shows' neighborhood
    if "(" in s.venue:
        v, n = re.split("\(|\)", s.venue)[0:2]
        if n in venues_shorthand: s.neighborhood = venues_shorthand[n]
        s.venue = v.strip()

    # Grooms two_drink_min
    if s.two_drink_min == "No": s.two_drink_min = False
    if s.two_drink_min == "Yes": s.two_drink_min = True
    return s

#####
# Determines if show should be put in database
#####
def vet_show(mycursor, db, s):
    print("Entering vet_show()")
    # If no lineup, else check to see if show is accounted for
    if len(s.lineup)==0: return True
    # If lineup 
    sql = f"SELECT * FROM shows_table WHERE name = '{s.name}' AND dt = '{s.datetime_}';"
    result = execute_fetchone(mycursor, sql)
    if result: # Show exists in database
        print("Show already found!")
        return True
        # Attempt to cross-ref lineup length but adds too much user intervention
        # sql = f"SELECT COUNT(*) FROM show_comedians_table WHERE s_id = {result[0]};"
        # count = execute_fetchone(mycursor, sql)[0]
        # if count == len(s.lineup):  return True # We know we got all lineup data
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
    print("Entering add_to_venues_table()")
    # Check to see if venue is in database
    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{s.venue}%' AND neighborhood LIKE '%{s.neighborhood}%' AND room = '{s.room}' ;"
    result = execute_fetchone(mycursor, sql)
    # Venue accounted for
    if result: 
        print("Venue found!")
        return
    # Venue not accounted for
    print(f"Trying to add: {s.venue}, {s.neighborhood}, {s.room}")
    # Checks for similar venues, maybe misspelled
    sql = f"SELECT * FROM venues_table WHERE name LIKE '%{s.venue}%' OR address = '{s.address}';"
    for x in execute_fetchall(mycursor, sql): print(x)
    while True:
        response = input("Do we want to add venue to the database [y/n]: ")
        if response == "n": 
            response = input("Search venue-name to use, enter venue_id, or [ENTER] to skip: ")
            if bool(response) == False: continue
            elif response.isnumeric():
                sql = f"SELECT * FROM venues_table WHERE id = {response};"
                result = execute_fetchone(mycursor, sql)
                s.venue = result[1].replace("'", "''")
                s.neighborhood = result[3] # Updates show neighborhood
                s.room = result[4] # Updates show room
                return
            elif all(x.isalpha() or x.isspace() or x.isnumeric() for x in response): # Search feature
                sql = f"SELECT * FROM venues_table WHERE name LIKE '%{response}%' ;"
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
            if parm == "venue": s.venue = s.venue.replace("'", "''")
        if not response: break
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

#####
# Comedians_Table Section
#####
def add_to_comedians_table(mycursor, db, s):
    print("Entering add_to_comedians_table()")
    # Stores any name changes
    final_lineup = list()
    # Iterates over lineup
    for c in s.lineup:
        if len(c) == 0: continue # Skips blank entries
        # Found comedian by json name
        full_name = c.title()
        first_name, last_name = full_name.split()[0], " ".join(full_name.split()[1:])
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{first_name}' AND last_name = '{last_name}';"
        result = execute_fetchone(mycursor, sql)
        if result:
            print("Comedian found!")
            final_lineup.append(full_name)
            continue
        # Check if json name is close to anyhting in database
        sql = f"SELECT * FROM comedians_table WHERE first_name LIKE '%{first_name}%' OR last_name LIKE '%{last_name}%';"
        result = execute_fetchall(mycursor, sql)
        next_loop = False
        if result:
            for x in result: print(x)
            while True:
                response = input(f"Is comedian {full_name} in the database [y/n/x to skip]: ")
                if response == "y": 
                    response = input("Enter comedian_id to use ['n' to reanswer previous question]: ")
                    if response == "n" or response.isalpha() or response == "" or response == None: continue
                    else: response = int(response)
                    sql = f"SELECT * FROM comedians_table WHERE id = {response};"
                    result = execute_fetchone(mycursor, sql)
                    if not result: continue # if result = None
                    final_lineup.append(" ".join(result[1:]).replace("'","''"))
                    next_loop = True
                    break
                if response == "n":
                    break
                if response == "x":
                    next_loop = True
                    break
        if next_loop: continue # Ensure that's we don't break the program
        # Comedian must be new, asks user to add
        while True:
            response = input(f"Want to add comedian to the database: {full_name} [y/n]: ")
            if response == "y": 
                entered_name = input("Enter comedian name for database [ENTER to add proposed name]: ")
                if entered_name: 
                    # User typed in name
                    # entered_name = entered_name.replace("'", "''")
                    final_lineup.append(entered_name)
                    break
                else:
                    # User hit [ENTER]
                    entered_name = full_name
                    final_lineup.append(entered_name)
                    break
            if response =="n": break
        if response == "n": continue
        # Adds comedian to database
        first_name = entered_name.split()[0]
        last_name = " ".join(entered_name.split()[1:])
        # Checks if entered name already in comedians
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{first_name}' AND last_name = '{last_name}';"
        result = execute_fetchone(mycursor, sql)
        if result:
            print("Entered comedian found.")
            continue
        sql = f"INSERT INTO comedians_table (first_name, last_name) VALUES ('{first_name}', '{last_name}');"
        execute_commit(mycursor, db, sql)
    # Uniqifies list quickly
    final_lineup = list(set([x.strip() for x in final_lineup]))
    # Updating show's lineup with new comedian changes (ie. fixes misspellings)
    s.update("lineup", final_lineup)
    print(f"Updated lineup: {s.lineup}")
    return

#####
# Shows_Comedians Table Section
#####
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
        first_name, last_name = full_name.split()[0], " ".join(full_name.split()[1:])
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{first_name}' AND last_name = '{last_name}';"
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
    
    mycursor = db.cursor(buffered=True) # Cursor for MySql commands

    list_of_files = sorted(os.listdir(dirpath)) # Sorted directory
    
    files_to_skip = set()
    with open("backfill_completed.txt", "r") as bfc:
        for line in bfc:
            files_to_skip.add(line.strip())

    exemptions = {"DS_Store", "test"} # Exemptions

    # Opens each file in entered dir
    for filename in list_of_files:
        if any(x in filename for x in exemptions): continue
        if filename in files_to_skip: continue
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
                s = groom(s) # Groom shows
                if vet_show(mycursor, db, s): # returns skippable = True or False
                    print("Skipping show.")
                    continue
                add_to_venues_table(mycursor, db, s) # Add venue
                add_to_shows_table(mycursor, db, s) # Add show
                add_to_comedians_table(mycursor, db, s) # Adds comedians from show
                add_to_show_comedians_table(mycursor, db, s) # Adds to show_comedians_table

        # Adds filename to backfill_completed.txt file
        with open("backfill_completed.txt", "a") as myfile: myfile.write("\n"+filename)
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