"""
With user input, helps determine which shows are
selected and the put into output json file.
Last worked on: 09/15/2022
"""

# Imported libraries
import operator

def pick_enumerated(sorted_shows: list()):
    print("Entering pick_shows.py: pick_enumerated()")
    picks, rejects = list(), list()

    # Print all options to console, enumerated
    for number, show in enumerate(sorted_shows, start=1):
        print(number, show)

    # Pick shows
    while len(picks) < 10:
        entry = input("Pick shows via number (ie. 3 4 7 etc.): ")
        nums = [int(x.strip()) for x in entry.split()]
        for n in nums: # nums = [4, 6, 12, 13, 14, ... ]
            if sorted_shows[n-1].sold_out == True:
                print("Waring: Show sold out. Please pick another show.")
                continue
            picks.append(sorted_shows[n-1]) # Correct indexing
        
    # Checks for exactly 10 shows
    while len(picks) > 10:
        insurance_list = list()
        for number, show in enumerate(picks, start=1):
            print(number, show)
        print(f"Warning: Too many shows selected. Please lose {len(picks)-10} shows.")
        entry = input("Pick shows to lose via number (ie. 3 4 7 etc.): ")
        nums = [int(x.strip()) for x in entry.split(",")]
        for i in range(0, len(picks)):
            if i+1 in nums: continue
            else: insurance_list.append(picks[i])
        picks = insurance_list

    # Resort before leaving to json
    sorted_picks = sorted(picks, key=operator.attrgetter('datetime_'))
    return sorted_picks

# def pick(sorted_shows: list()):
#     # Prompt user for picked show
#     picks, rejects = list(), list()
#     print("Entering picked_shows.py")

#     # Present every show once
#     while sorted_shows:
#         val, p = None, sorted_shows.pop(0)
#         print(p)
#         while val != "y" or val != "n":
#             val = input("\"y\"-yes, \"n\"-no, \"p\"-print: ")
#             if val == "y": 
#                 picks.append(p)
#                 print(f"Length of picks: {len(picks)}")
#                 break
#             elif val == "n": 
#                 rejects.append(p)
#                 break
#             elif val == "p":
#                 print(picks)
#             else:
#                 continue
		
# 	# Checks if >10 or <10 shows selected
# 	# Explores picks if more, rejects if less
#     print(f"Picks: {picks}")
#     print(f"Rejects: {rejects}")
#     while len(picks) > 10:
#         print(f"Too many shows selected: {len(picks)}")
#         val, p = None, picks.pop(0)
#         print(p)
#         while val != "y" or val != "n" or val != "p":
#             val = input("\"y\"-yes, \"n\"-no, \"p\"-print: ")
#             if val == "y":
#                 picks.append(p)
#                 break
#             elif val == "n":
#                 rejects.append(p)
#                 break
#             elif val == "p":
#                 print(picks)
#             else: continue

#     while len(picks) < 10 and len(rejects) != 0 :
#         print(f"Too little picks selected: {len(picks)}")
#         val, r = None, rejects.pop(0)
#         print(r)
#         while val != "y" or val != "n":
#             val = input("\"y\"-yes, \"n\"-no: ")
#             if val == "y": 
#                 picks.append(r)
#                 break
#             elif val == "n":
#                 rejects.append(r)
#                 break
#             else: continue
    
#     print(f"Successfully found 10 shows to promote: {len(picks)}")
#     print(f"Looking through picks for updates.")
    
#     # Update picks before export to json
#     for p in picks:
#         val = None
#         while val != "x":
#             print(p)
#             val = input("Enter update command [\"update <parm> <val>\", \"p\" for print-out, \"x\" for next]: ")
#             if "update" in val:
#                 parm_val, new_val = val.split()[1], " ".join(val.split()[2:])
#                 p.update(parm_val, new_val)
#                 # print(f"Show has been successfully updated: {p}")
#             if val=="p":
#                 print(picks)

#     sorted_picks = sorted(picks, key=operator.attrgetter('datetime_'))
#     return sorted_picks