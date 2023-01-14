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

# Hard-coded threshold to be considered a match
threshold = 3

def levenshtein_lineup(mycursor, db, s):
    print("Entering levenshtein_lineup()")

    # Return lineup
    levenshtein_lineup = list()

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
            levenshtein_lineup.append(c1) # Retrun submitted comedian spelling
        else:
            levenshtein_lineup.append(candidate) # If score is better than threshold, take Levenshtein suggestion

    # Returns levenshtein lineup
    print(f"Returning levenshtein lineup: {levenshtein_lineup}")
    return levenshtein_lineup