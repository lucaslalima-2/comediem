"""
Tries to vet show before appending to database.
"""

from comediem.database.backfill.execute_commands import *
from comediem.database.backfill.levenshtein_algorithms import *

# Function
def skip_show(mycursor, db, s):
    print("Entering skip_show()")
    
    # If no lineup, else check to see if show is accounted for
    if len(s.lineup)==0: return True
    
    # Grooms name for search
    sql_name = s.name.replace("'","''")

    # If lineup
    sql = f"SELECT * FROM shows_table WHERE name = '{sql_name}' AND dt = '{s.datetime_}';"
    result = execute_fetchone(mycursor, sql)

    # Show exists in database    
    if result:
        print("Show already found!")
        return True

    # Check if show at that venue at that time
    s.venue = levenshtein_venue(mycursor, db, s, threshold=10)
    venue_id = f"SELECT * FROM venues_table WHERE name = '{s.venue}' and room = '{s.room}';"
    returned_venue_id = execute_fetchone(mycursor, sql)
    print(f"Selecting venue_id: {returned_venue_id}")

    if returned_venue_id:
        sql = f"SELECT * FROM shows_table WHERE venue_id '{returned_venue_id}' AND dt = '{s.datetime_}';"
        result = execute_fetchone(mycursor, sql)

    # Show doesn't exist in database
    if not result:
        print("Show not found.")
        print(s.audit_show_data())
        while True:
            response = input("Do you want to add show [y/n]: ")
            if response == "y": return False
            if response == "n": return True
    return False
