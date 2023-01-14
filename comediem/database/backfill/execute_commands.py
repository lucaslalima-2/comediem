"""
Useful, quick functions --- MySQL executes + fetches for backfill procedure
"""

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