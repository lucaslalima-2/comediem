"""
File was created cause levenshtein_venues algorithm had a threshold too high
and was adding duplicates of shows with different venue.

Process:
    For each show in database:
        Check if another show by the same name and datetime exists
        Then prompt user to delete one if duplicates exist

/!\ WARNING: If a venue has shows at the same exact times, like The Stand does
in the upstairs and the downstairs, simulteanouesly, it will delete one of those shows.
The SQL command in line 29 needs to get smart to parse for shows with similar names.
"""
import mysql.connector
from execute_commands import *

def main():
    # Make connection to database
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="password",
        database="comediem"
    )
    
    # Cursor for MySql commands
    mycursor = db.cursor(buffered=True)
    
    sql = "SELECT shows_table.dt, shows_table.venue_id, GROUP_CONCAT(shows_table.id) \
        FROM shows_table \
        GROUP BY shows_table.dt, shows_table.venue_id \
        HAVING COUNT(*) > 1;"
    result = execute_fetchall(mycursor, sql)

    for s in result:
        # From here I manually walked through the db and deleted the show with less comedians
        # Using the values provided by the GROUP_CONCAT() field
        # SELECT * FROM show_comedians_table WHERE s_id = 608 or s_id = 609;

        dup1, dup2 = s[-1].split(",")[:]

        sql = f"SELECT COUNT(*) FROM show_comedians_table WHERE s_id = {dup1};"
        dup1_c_count = execute_fetchone(mycursor, sql)[0]
        sql = f"SELECT COUNT(*) FROM show_comedians_table WHERE s_id = {dup2};"
        dup2_c_count = execute_fetchone(mycursor, sql)[0]
        id_to_delete = dup1 if dup1_c_count < dup2_c_count else dup2 
        
        # Deletes dup with less comedians
        sql_sct = f"DELETE FROM show_comedians_table WHERE s_id = {id_to_delete};"
        execute_commit(mycursor, db, sql_sct)
        sql_st = f"DELETE FROM shows_table WHERE id = {id_to_delete};"
        execute_commit(mycursor, db, sql_st)
    return

if __name__ == "__main__":
    main()