"""
The following function grooms shows as accurately as possible to make the backfill process
as quick as possible.

Necessary because bad decisions were made early when parsers were made.
"""

# Imported libraries
import re

venues_shorthand = {
    "LES": "Lower East Side",
    "Wburg": "Williamsburg",
    "Green. Vil.": "Greenwich Village",
    "Gren. Vil.":"Greenwich Village",
    "E. Vil.": "East Village",
    "Bshwk": "Bushwick",
    "Gowanus":"Gowanus"
}

# Function
def groom(s):
    print("Entering groom()")

    # Removes white space
    s.venue = s.venue.strip()

    # Broadway Comedy Club
    if "Broadway Comedy Club" in s.venue in s.venue:
        if "Main Room" in s.venue: s.room = "Main"
        if "Red Room" in s.venue: s.room = "Red"
        s.venue = "Broadway Comedy Club"
        s.neighborhood = "Hell's Kitchen"

    # BKLYN Comedy Club
    bklyn = ["Brooklyn Comedy Club", "BKLYN Comedy Club"]
    if any(x in s.venue for x in bklyn):
        s.venue = "BKLYN Comedy Club"
        s.neighborhood = "Williamsburg"
        s.lineup = [x.replace("Host", "") for x in s.lineup]
        s.lineup = [x.replace("Featuring: ", "") for x in s.lineup]
    
    # Carolines On Broadway
    if "Carolines" in s.venue: s.neighborhood = "Theater District"

    # Comedy Cellar groom
    if "The Comedy Cellar" in s.venue:
        rooms = {
            "MacDougal St":"MacDougal Street",
            "MacDougal Street":"MacDougal Street",
            "Village Underground":"Village Underground",
            "FBPC Lounge": "Fat Black Pussycat Lounge",
            "FBPC Bar": "Fat Black Pussycat Bar",
            "Fat Black Pussycat Lounge": "Fat Black Pussycat Lounge",
            "Fat Black Pussycat Bar": "Fat Black Pussycat Bar",
            "Fat Black Pussycat": "Fat Black Pussycat Lounge"
        }
        if s.name in rooms:
            s.room = rooms[s.name]
            s.name = "The Comedy Cellar"
        if "FBPC" in s.name: s.room = "Fat Black Pussycat Lounge"
        s.neighborhood = "Greenwich Village"

    # The Comedy Shop
    if "The Comedy Shop" in s.venue: s.neighborhood = "Greenwich Village"

    # Comic Strip Live NYC
    cs = ["The Comic Strip", "Comic Strip Live NYC"]
    if any(x in s.venue for x in cs):
        s.venue = "Comic Strip Live NYC"
        s.neighborhood = "Upper East Side"

    # Eastville
    if "Eastville" in s.venue: 
        s.venue = "Eastville Comedy Club"
        s.neighborhood = "Boerum Hill"

    # Greenwich Village Comedy Club
    gv = ["Greenwich Village CC", "Greenwich Vill. CC"]
    if any(x in s.venue for x in gv):
        s.venue = "Greenwich Village Comedy Club"
        s.neighborhood = "Greenwich Village"

    # Gotham Comedy Club
    if "Gotham" in s.venue:
        s.venue = "Gotham Comedy Club"
        s.neighborhood = "Chelsea"
    if "Gotham's All-Stars" in s.name: s.name = "Gotham All-Stars"

    if "Grisly Pear" in s.venue:
        if "Midtown" in s.venue: s.neighborhood = "Midtown"
        if "Greenwich Village" in s.venue: s.neighborhood = "Greenwich Village"
        s.venue = "Grisly Pear"

    # NYCC
    if "NYCC" in s.venue: s.venue = "New York Comedy Club"
    if "New York Comedy Club" in s.venue:
        if "Midtown" in s.venue or "Midtown" in s.name: s.neighborhood = "Midtown"
        if "East Village" in s.venue or "East Village" in s.name: s.neighborhood = "East Village"
        s.venue = "New York Comedy Club"

    # St. Marks CC
    if re.search("ST.*MARK", s.venue.upper()): 
        s.venue = "St. Marks Comedy Club"
        s.neighborhood = "East Village"

    # Stand Up NY
    if "Stand Up NY" in s.venue: s.neighborhood = "Upper West Side"

    # The Stand
    if "The Stand" in s.venue: 
        if "Upstairs" in s.venue: s.room = "Upstairs"
        if "Main" in s.venue: s.room = "Main"
        s.neighborhood = "Union Square"
        s.venue = "The Stand"

    # The Tiny Cupboard
    if "Tiny Cupboard" in s.venue: s.neighborhood = "Bushwick"

    # Westside CC
    ws = ["Westside", "West Side"]
    if any(x.upper() in s.venue.upper() for x in ws): 
        s.venue = "West Side Comedy Club"
        s.neighborhood = "Upper West Side"

    # Freelance show two-liners
    if re.search("QED", s.venue.upper()): s.venue = "Q.E.D."; s.neighborhood = "Astoria"
    if re.search("Pete's Candy Store", s.venue): s.neighborhood = "Williamsburg"
    if re.search("Penny Jo's", s.venue): s.neighborhood = "Washington Heights"
    if re.search("Ferns", s.venue): s.neighborhood = "East Village"
    if re.search("Three Diamond Door", s.venue): s.venue = "Three Diamond Door"; s.neighborhood = "Bushwick"
    if re.search("Juke.*Bar", s.venue): s.venue = "The Juke Bar"; s.neighborhood = "East Village"
    if re.search("Friends.*Lovers", s.venue): s.venue = "Friends And Lovers"; s.neighborhood = "Prospect Heights"
    if re.search("Halyard", s.venue): s.venue = "Halyards"; s.neighborhood = "Gowanus"
    if re.search("Ten Degrees", s.venue): s.venue = "Ten Degrees Bar"; s.neighborhood="East Village"
    if re.search("Grove 34", s.venue): s.neighborhood="Astoria"
    if re.search("O'Keefe's", s.venue): s.neighborhood="Brooklyn Heights"
    
    # Grooms prices with value = "Lookup"
    if s.price is None: s.price = 0
    elif isinstance(s.price, float) or isinstance(s.price, int): s.price = str(int(s.price))
    elif isinstance(s.price, list): s.price = s.price[0]
    elif len(s.price.split()) > 1: s.price = s.price[0]
    elif isinstance(s.price, str):
        s.price = s.price.lstrip("$")
        if s.price == "Lookup" or s.price.upper() == "FREE" or s.price == "Donation": s.price = 0
        elif s.price.isnumeric(): s.price = str(int(float(s.price)))
        else: s.price = 0
    else: pass

    # Grooms venue for apostrophes in venue, name, neighborhood (ie. Pete's Candy Store)
    #if "'" in s.venue: s.venue = s.venue.replace("'","''")
    #if "'" in s.name: s.name = s.name.replace("'","''")
    #if isinstance(s.neighborhood, str):
    #    if "'" in s.neighborhood: s.neighborhood = s.neighborhood.replace("'","''")

    # Greps manually inputs shows' neighborhood
    if "(" in s.venue:
        v, n = re.split("\(|\)", s.venue)[0:2]
        print(f"Looking for neighborhood shorthand: {n}")
        if n in venues_shorthand: 
            s.neighborhood = venues_shorthand[n]
            print(f"Found neighborhood: {s.neighborhood}")
        s.venue = v.strip()

    # Grooms two_drink_min
    if s.two_drink_min == "No": s.two_drink_min = False
    if s.two_drink_min == "Yes": s.two_drink_min = True
    return s