/*
Loads picks' venue, room, and neighborhood and builds string to put on posts.
*/

// Global variables
room_count = {
    // "NYCC":1,
    // "Broadway Comedy Club":1,
    // "The Barbershop":1,
    // "Carolines on Broadway":1,
    // "BKLYN Comedy Club":1,
    // "Comedy Cellar":1,
    // "The Comedy Shop":1,
    // "The Comic Strip":1,
    // "Eastville":1,
    // "Gotham Comedy Club":1,
    // "Greenwich Village Comedy Club":1,
    // "The Grisly Pear":1,
    // "The Gutter":1,
    // "Stand Up NY":1,
    // "The Tiny Cupboard":1,
    // "Tribeca Comedy Club":1,
    // "Westside Comedy Club":1
    "The Stand": 2
};

n_abbrs = {
    "Astoria":"Astoria",
    "Bay Ridge":"Bay Ridge",
    "Boerum Hill": "Boe. Hill",
    "Bushwick":"Bshwk",
    "Brooklyn Heights":"Bklyn Hts.",
    "Chelsea":"Chelsea",
    "Crown Heights":"Crwn. Hts.",
    "Dumbo":"Dumbo",
    "East Harlem": "E. Harlem",
    "East Williamsburg":"E. Wburg",
    "East Village":"E. Vil.",
    "Flatbush":"Fltbsh",
    "Gowanus":"Gowanus",
    "Gramercy":"Gramercy",
    "Greenpoint":"Grnpt.",
    "Greenwich Village":"Green. Vil.",
    "Harlem":"Harlem",
    "Kips Bay":"Kips Bay",
    "Lower East Side":"LES",
    "Midtown":"Midtown",
    "Ocean Hill":"Ocn. Hill",
    "Park Slope": "Pk. Slp.",
    "Prospect Heights":"Pspt. Hts.",
    "Ridgewood":"Ridgewood",
    "Sugar Hill":"Sugar Hill",
    "Times Square":"Times Sq.",
    "Union Square":"Union Sq.",
    "Williamsburg":"Wburg",
    "Upper West Side":"UWS",
    "Upper East Side":"UES",
    "West Village":"W. Vil.",
    "Williamsburg-Greenpoint":"Wburg-Grnpt.",
    "Woodside":"Woodside"
}

// Read-in Json function
function build_venue_str(pick) {
    // Builds final_string
    final_string = pick.venue;
    if(room_count[pick.venue]!=null && room_count[pick.venue]>1){final_string += " - "+pick.room;}
    if(n_abbrs[pick.neighborhood]!=null){final_string += " ("+n_abbrs[pick.neighborhood]+")";}
    return final_string;
};// function loadJSON