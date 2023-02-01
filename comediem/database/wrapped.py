"""
Depending on the flag used in the execution of this script you'll get a different SQL
command to provide you with wrapped data.
    
[mandatory]
    -d1 Beginning date
    -d2 End date
[optional]
    -total_comedians    Total number of comedians
    -total_venues       Total number of venues
"""

# Imported libraries
import argparse
import mysql.connector
from backfill.execute_commands import *
from typing import Iterable, Tuple
from itertools import combinations

# Functions for -duos arg 
# Written by Matthew Conniff 1/25/2023
# from comediem.classes.show import Show
# from comediem.database.models import ShowModel
# showmodels = ShowModel.query.all()
def gen_duos(lineups: Iterable[dict]):
    for key,lineup in lineups.items():
        for combo in combinations(sorted(lineup), 2):
            yield combo

def get_top(combos: Iterable[Tuple[str, str]], k: int):
    counts = {}
    for combo in combos:
        counts[combo] = counts.get(combo, 0) + 1
    # print("counts: ", len(counts))
    sorted_counts = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    return sorted_counts

# Function
def main(args):
    # Make connection to database
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="password",
        database="comediem"
    )
    
    # Cursor for MySql commands
    mycursor = db.cursor(buffered=True)
    
    # CL executables
    # Returns the total number of uniq comedians between timestamps
    if args.uniq_comedians:
        sql = f"SELECT COUNT(DISTINCT(c_id)) FROM shows_table \
            INNER JOIN show_comedians_table \
            ON shows_table.id = show_comedians_table.s_id \
            WHERE shows_table.dt > '{args.d1}' AND shows_table.dt < '{args.d2}';"
        result = execute_fetchone(mycursor, sql)[0]
        print(f"Unique comeidans encountered between {args.d1} & {args.d2}: {result}")

    # Returns number of uniq comedians between timestamps
    if args.uniq_venues:
        sql = f"SELECT COUNT(DISTINCT(venues_table.id)) FROM shows_table \
            INNER JOIN venues_table \
            ON shows_table.venue_id = venues_table.id \
            WHERE shows_table.dt > '{args.d1}' AND shows_table.dt < '{args.d2}';"
        result = execute_fetchone(mycursor, sql)[0]
        print(f"Unique venues encountered between {args.d1} & {args.d2}: {result}")
        return

    # Returns venues most frequent performers
    if args.venues_top_performers:
        sql = f"SELECT \
            venues_table.id, venues_table.name, comedians_table.id, first_name, last_name, COUNT(c_id) as 'occ' \
            FROM shows_table \
            INNER JOIN show_comedians_table \
            ON shows_table.id = show_comedians_table.s_id \
            INNER JOIN comedians_table \
            ON show_comedians_table.c_id = comedians_table.id \
            INNER JOIN venues_table \
            ON shows_table.venue_id = venues_table.id \
            WHERE shows_table.dt > '{args.d1}' AND shows_table.dt < '{args.d2}' \
            GROUP BY \
            venues_table.id, comedians_table.id\
            ORDER BY \
            occ DESC;"
        result = execute_fetchall(mycursor, sql) # Returns every performer for every venue, tallied
        
        # Tallies comeidans at venues, doesn't take room into account
        venues = dict()
        for r in result:
            if r[1] in venues:
                venues[r[1]].append((r[-3], r[-2], r[-1])) # ('Sergio', 'Chicon', 10)
            else:
                venues[r[1]] = [ (r[-3], r[-2], r[-1]) ]
        
        # Print top performers
        number_of_comedians_to_see = 15
        for v,p in venues.items():
            print(v)
            for count in range(0, min(len(p),number_of_comedians_to_see)):
                print(p[count])
            print("")
        return

    # Returns comedians who spent the most time in green rooms together
    if args.duos:
        sql = f"SELECT show_comedians_table.s_id, first_name, last_name \
            FROM shows_table \
            INNER JOIN show_comedians_table ON shows_table.id = show_comedians_table.s_id \
            INNER JOIN comedians_table ON show_comedians_table.c_id = comedians_table.id \
            WHERE shows_table.dt > '{args.d1}' AND shows_table.dt < '{args.d2}' ;"
        result = execute_fetchall(mycursor, sql)
        # Reassembles lineups
        lineups = dict()
        for r in result:
            if r[0] in lineups: lineups[r[0]].append(" ".join(r[1:]))
            else: lineups[r[0]] = [ " ".join(r[1:])]
        top_duos = get_top(gen_duos(lineups), 5)
        for k in top_duos: print(k)
        return
        
    # Returns top comedians perfroming at different times in the night
    if args.birds:
        number_of_comedians_to_see = 10
        early_sql = f"SELECT first_name, last_name \
            FROM shows_table INNER JOIN show_comedians_table ON shows_table.id = show_comedians_table.s_id \
            INNER JOIN comedians_table ON show_comedians_table.c_id = comedians_table.id \
            WHERE shows_table.dt BETWEEN '{args.d1}' AND '{args.d2}' \
            AND HOUR(shows_table.dt) BETWEEN 2 AND 20;" # between 2 am and 8 pm
        primetime_sql = f"SELECT first_name, last_name \
            FROM shows_table INNER JOIN show_comedians_table ON shows_table.id = show_comedians_table.s_id \
            INNER JOIN comedians_table ON show_comedians_table.c_id = comedians_table.id \
            WHERE shows_table.dt BETWEEN '{args.d1}' AND '{args.d2}' \
            AND HOUR(shows_table.dt) BETWEEN 20 AND 23;" # between 8 pm and 11 pm
        night_owl_sql = f"SELECT first_name, last_name \
            FROM shows_table INNER JOIN show_comedians_table ON shows_table.id = show_comedians_table.s_id \
            INNER JOIN comedians_table ON show_comedians_table.c_id = comedians_table.id \
            WHERE shows_table.dt BETWEEN '{args.d1}' AND '{args.d2}' \
            AND (HOUR(shows_table.dt) BETWEEN 0 AND 3) OR (HOUR(shows_table.dt) BETWEEN 23 AND 24);" # between midnight-3 am OR 11-midnight
        early = execute_fetchall(mycursor, early_sql)
        primetime = execute_fetchall(mycursor, primetime_sql)
        night_owl = execute_fetchall(mycursor, night_owl_sql)
        e_count, p_count, n_count = dict(), dict(), dict()
        for e in early:
            c = " ".join(e[:])
            if c in e_count: e_count[c] += 1
            else: e_count[c] = 1
        for p in primetime:
            c = " ".join(p[:])
            if c in p_count: p_count[c] += 1
            else: p_count[c] = 1
        for n in night_owl:
            c = " ".join(n[:])
            if c in n_count: n_count[c] += 1
            else: n_count[c] = 1
        sorted_early = sorted(e_count.items(), key=lambda kv: kv[1], reverse=True)
        sorted_primetime = sorted(p_count.items(), key=lambda kv: kv[1], reverse=True)
        sorted_night_owl = sorted(n_count.items(), key=lambda kv: kv[1], reverse=True)
        
        for i in range(0, number_of_comedians_to_see):
            print(sorted_early[i])
        print("")
        for i in range(0, number_of_comedians_to_see):
            print(sorted_primetime[i])
        print("")
        for i in range(0, number_of_comedians_to_see):
            print(sorted_night_owl[i])
        return
    return

# Anchor
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-d1", help="Target Start Date: {yyyy}-{mm}-{dd}", required=True)
    parser.add_argument("-d2", help="Target End Date: {yyyy}-{mm}-{dd}", required=True)
    parser.add_argument("-uniq_comedians", help="Returns total number of comedians between dates", required=False, action="store_true")
    parser.add_argument("-uniq_venues", help="Returns total number of venues between dates", required=False, action="store_true")
    parser.add_argument("-venues_top_performers", help="Returns top comedians appearances per venue between dates", required=False, action="store_true")
    parser.add_argument("-duos", help="Returns top duo appearances on lineups", required=False, action="store_true")
    parser.add_argument("-birds", help="Returns top performers for different times of the night", required=False, action="store_true")
    args = parser.parse_args()
    main(args)