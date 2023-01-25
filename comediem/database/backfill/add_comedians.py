"""
Function adds comedians to table
"""

from comediem.database.backfill.execute_commands import *


# Function
#####
def add_to_comedians_table(mycursor, db, s):
    print("Entering add_to_comedians_table()")    
    # Stores any name changes
    final_lineup = list()
    # Iterates over lineup
    for c in s.lineup:
        # Finds levenshtein name in database
        #c = c.replace("'", "''")
        full_name = c.title()
        first_name, last_name = c.title().split()[0], " ".join(c.title().split()[1:])
        sql_fn, sql_ln = first_name.replace("'", "''").replace(" ", ".*"), last_name.replace("'","''").replace(" ", ".*")
        
        # Checks if in database
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{sql_fn}' AND last_name = '{sql_ln}';"
        result = execute_fetchone(mycursor, sql)
        if result:
            print("Comedian found!")
            final_lineup.append(full_name)
            continue

        # Check if similiar name in database, not caught by levenshtein algorithm threshold
        if sql_ln == "":
            sql = f"SELECT * FROM comedians_table WHERE first_name REGEXP '{sql_fn}';"
        else:
            sql = f"SELECT * FROM comedians_table WHERE first_name REGEXP '{sql_fn}' AND last_name REGEXP '{sql_ln}';"
        result = execute_fetchall(mycursor, sql)

        # Check just last name
        if len(result)==0 and len(sql_ln)>=1:
            print("Nothing found. Trying just last name.")
            sql = f"SELECT * FROM comedians_table WHERE last_name REGEXP '{sql_ln}';"
            result = execute_fetchall(mycursor, sql)

        # Asks user if comedian is under different name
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
                    # final_lineup.append(" ".join(result[1:]).replace("'","''"))
                    final_lineup.append(" ".join(result[1:]))
                    next_loop = True
                    break
                if response == "n":
                    break
                if response == "x":
                    next_loop = True
                    break

        # Comedian was added, or voluntarily skpped
        if next_loop: continue

        # Comedian must be new, user asked to add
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
            if response == "n":
                while True:
                    r = input("Search for exisiting comedian [ENTER to break, enter id if possible]: ")
                    if bool(r) == False: break
                    elif r.isnumeric():
                        sql = f"SELECT * FROM comedians_table WHERE id = {r};"
                        result = execute_fetchone(mycursor, sql)
                        final_lineup.append(" ".join(result[1:3]))
                        break
                    elif all(x.isalpha() or x.isspace() or x=="." for x in response): # Search feature
                        sql = f"SELECT * FROM comedians_table WHERE first_name REGEXP '{r}' OR last_name REGEXP '{r}' ;"
                        for x in execute_fetchall(mycursor, sql): print(x)
                    else: 
                        print("Unexpected input type.")
                        continue
                break
        if response == "n": continue

        # Adds comedian to database
        first_name, last_name = entered_name.split()[0], " ".join(entered_name.split()[1:])
        sql_fn = entered_name.split()[0].replace("'","''")
        sql_ln = " ".join(entered_name.split()[1:]).replace("'","''")

        # Checks if entered name already in comedians
        sql = f"SELECT * FROM comedians_table WHERE first_name = '{sql_fn}' AND last_name = '{sql_ln}';"
        result = execute_fetchone(mycursor, sql)
        if result:
            print("Entered comedian found.")
            continue
        sql = f"INSERT INTO comedians_table (first_name, last_name) VALUES ('{sql_fn}', '{sql_ln}');"
        execute_commit(mycursor, db, sql)

    # Uniqifies list quickly
    final_lineup = list(set([x.strip() for x in final_lineup]))
    
    # Updating show's lineup with new comedian changes (ie. fixes misspellings)
    s.update("lineup", final_lineup)
    print(f"Updated lineup: {s.lineup}")
    
    return