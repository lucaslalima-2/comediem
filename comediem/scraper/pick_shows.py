"""
With user input, helps determine which shows are
selected and the put into output json file.
"""

# Imported libraries
import operator

def pick_enumerated(sorted_shows: list(), override: bool()):
    print("Entering pick_shows.py: pick_enumerated()")
    picks, rejects = list(), list()

    # Removes sold_out shows
    available_shows = [x for x in sorted_shows if x.sold_out == False]

    # Print all options to console, enumerated
    for number, show in enumerate(available_shows, start=1):
        print(f"[{number}] {show}")

    # Pick shows
    while len(picks) < 10:
        entry = input("Pick shows via number (ie. 3 4 7 etc.): ")
        nums = [int(x.strip()) for x in entry.split()]
        for n in nums: # nums = [4, 6, 12, 13, 14, ... ]
            if available_shows[n-1].sold_out == True:
                print("Waring: Show sold out. Please pick another show.")
                continue
            picks.append(available_shows[n-1]) # Correct indexing
        
    sorted_picks = sorted(picks, key=operator.attrgetter('datetime_'))

    # Checks for exactly 10 shows
    if not override:
        while len(sorted_picks) > 10:
            insurance_list = list()
            for number, show in enumerate(sorted_picks, start=1):
                print(f"[{number}] {show}")
            print(f"Warning: Too many shows selected. Please lose {len(sorted_picks)-10} shows.")
            entry = input("Pick shows to lose via number (ie. 3 4 7 etc.): ")
            nums = [int(x.strip()) for x in entry.split()]
            for i in range(0, len(sorted_picks)):
                if i+1 in nums: continue
                else: insurance_list.append(sorted_picks[i])
            sorted_picks = insurance_list

    # Resort before leaving to json
    return_picks = sorted(sorted_picks, key=operator.attrgetter('datetime_'))
    return return_picks