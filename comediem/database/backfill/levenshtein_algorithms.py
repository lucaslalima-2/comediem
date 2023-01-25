"""
https://maxbachmann.github.io/Levenshtein/levenshtein.html#distance

Calculates the minimum number of insertions, deletions, 
and substitutions required to change one sequence into the other 
according to Levenshtein with custom costs for insertion, deletion and substitution

Parameters
    - s1 (Sequence[Hashable]) - First string to compare.
    - s2 (Sequence[Hashable]) - Second string to compare.
    - weights (Tuple[int, int, int] or None, optional) - The weights for the three operations in the form (insertion, deletion, substitution). Default is (1, 1, 1), which gives all three operations a weight of 1.
    - processor (callable, optional) - Optional callable that is used to preprocess the strings before comparing them. Default is None, which deactivates this behaviour.
    - score_cutoff (int, optional) - Maximum distance between s1 and s2, that is considered as a result. If the distance is bigger than score_cutoff, score_cutoff + 1 is returned instead. Default is None, which deactivates this behaviour.

Returns
    - distance - distance between s1 and s2

Return type
    - int

Raises
    - ValueError - If unsupported weights are provided a ValueError is thrown
"""

# Imported libraries
from comediem.database.backfill.execute_commands import *
import Levenshtein 

# Used in backfill_all.py
def levenshtein_lineup(mycursor, db, s, threshold):
    print("Entering levenshtein_lineup()")

    # Return lineup
    leven_lineup = list()

    # Stores all db comedians in list
    sql = "SELECT * FROM comedians_table;"
    result = execute_fetchall(mycursor, sql)
    db_comedians = [" ".join(x[1:]) for x in result]

    # For comedian in lineup, calcs levenshtein for each comedian in db
    for c1 in s.lineup:
        if bool(c1)==False: continue # Skips comedian = "" in lineup

        closest_matches = list()
        for c2 in db_comedians:
            closest_matches.append((c2, Levenshtein.distance(c1, c2, score_cutoff=threshold)))
        closest_matches.sort(key = lambda x: x[1])

        # Appends to new lineup, Levenshtein.distance returns threshold+1 if no matches
        candidate, score = closest_matches[0][0], closest_matches[0][1]
        if score >= threshold+1:
            leven_lineup.append(c1) # Retrun submitted comedian spelling
        else:
            leven_lineup.append(candidate) # If score is better than threshold, take Levenshtein suggestion

    # Returns leven_lineup
    print(f"Returning levenshtein lineup: {leven_lineup}")
    return leven_lineup

# Used in skip_shows.py 
def levenshtein_venue(mycursor, db, s, threshold):
    print("Entering levenshtein_venue()")

    # Return lineup
    leven_venues = list()

    # Stores all db comedians in list
    sql = "SELECT * FROM venues_table;"
    result = execute_fetchall(mycursor, sql)
    db_venues_names = [ x[1] for x in result]

    # Renames s.venue to closes thing in the database
    closest_matches = list()
    for v2 in db_venues_names:
        closest_matches.append( (v2, Levenshtein.distance(s.venue, v2, score_cutoff=threshold) ))
    closest_matches.sort(key = lambda x:x[1])
    # Appends to new venue, Levenshtein.distance returns threshold+1 if no matches
    candidate, score = closest_matches[0][0], closest_matches[0][1]
    if score >= threshold+1:
        leven_venues.append(s.venue) # Retrun submitted comedian spelling
    else:
        leven_venues.append(candidate) # If score is better than threshold, take Levenshtein suggestion

    # Return venue
    ans = leven_venues[0]

    # Returns levenshtein lineup
    print(f"Returning levenshtein venue: {ans}")
    return ans