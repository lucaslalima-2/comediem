"""
Tries to vet show before appending to database.
"""

from comediem.database.backfill.execute_commands import *

# Function
def skip_show(mycursor, db, s):
    print("Entering vet_show()")
    
    # If no lineup, else check to see if show is accounted for
    if len(s.lineup)==0: return True
    
    # If lineup 
    sql = f"SELECT * FROM shows_table WHERE name = '{s.name}' AND dt = '{s.datetime_}';"
    result = execute_fetchone(mycursor, sql)

    # Show exists in database    
    if result:
        print("Show already found!")
        return True
    
    # Show doesn't exist in database
    else:
        print("Show not found.")
        print(s.audit_show_data())
        while True:
            response = input("Do you want to add show [y/n]: ")
            if response == "y": return False
            if response == "n": return True
    return False
