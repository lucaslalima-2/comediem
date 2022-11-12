/*
Json file configurations can be found in ../Daily Outputs/tesy.json
[
    {
        "id": "<name of file>"",
        "title": "<title text of ps session>",
        "todo":[
            "<line 1 of ps session>",
            "<line 2 of ps session>",
            ...
        ],
        "summary": []
    },
    {
        ... <obj #2>
    }
]

Example setup for PS template youtube video used:
https://www.youtube.com/watch?v=LxxqxEVYfVc&t=411s -> tutorial
https://www.youtube.com/watch?v=9EOjmHlqWd8 -> resize
https://www.youtube.com/watch?v=x_rMhCz-MdQ -> listener
https://community.adobe.com/t5/photoshop-ecosystem-discussions/placing-layer-in-exact-position-related-to-canvas/td-p/9261283 -> resizing / moving
*/

// Imported files
#include json2.js;
#include load_json.jsx;
#include artLayer_set_fill.jsx;
#include reset_session_v3.jsx;
#include save_png.jsx;
#include place_file.jsx;
#include make_roast_battle_post.jsx;
// #include make_headliner_post.jsx;

// Global variables
var headshots_dir_path = "~/Desktop/Comediem/library/graphics/posts/comedian_headshots/"; // path to headshots
var picks_dir_path = "~/Desktop/Comediem/daily_outputs/json/picks/"
var x_center_pt = 367; // could be wrong
var y_center_pt = 336; // could be wrong
var x_center_px = 540; // center of 1080x1080 doc
var y_center_px = 540; // center of 1080x1080 doc
var headliner_headshot_y = 419; // 30 px below "Headliner Show"
var headliner_name_y = 287; // 30 px above healinder body
var headliner_body_y = 388; // 30 px below headliner name
var headliner_scale_factor = 40;
var showname_map_lb = 13; // lb of showname_map
var showname_map_ub = 18; // ub of showname_map
var secret_show_one_line_y = 473; // 30 px from "Secret Lineup"
var secret_show_two_line_y = 348; // 30 px from "Secret Lineup"
var secret_show_max_char = 13; // secret show max characters in line
var nameplate_map_lb = 10;
var nameplate_map_ub = 18;

// Used to generate file names
var num_to_alpha ={
    0:"A",
    1:"B",
    2:"C",
    3:"D",
    4:"E",
    5:"F",
    6:"G",
    7:"H",
    8:"I",
    9:"J"
};

// Used to format show name in posts
var showname_map = {
    13:30,
    14:29,
    15:28,
    16:27,
    17:26,
    18:25,
    19:23,
    20:23
};

// Title positions
var ensemble_one_line_title_loc_map = {
    2:[x_center_px, 318], // Two comedians, 90 px from foreground box
    3:[x_center_px, 305], // Three comedians
    4:[x_center_px, 250], // Four comedians, 81 px from foreground box // Done
    5:[x_center_px, 250], // Five comedian ensemble 81 px from foreground box // Done
    6:[x_center_px, 250] // Six comedian ensemble 81 px from foreground box // Done
}

var ensemble_two_line_title_loc_map = {
    2:[x_center_px, 254], // Two comedians, 60 px from foreground box
    3:[x_center_px, 235], // Three comedians ensemble 80 px from foreground box // Done
    4:[x_center_px, 187], // Four comedians // Done
    5:[x_center_px, 187], // Five comedian ensemble 40 px from foreground box // Done
    6:[x_center_px, 187] // Six comedian ensemble 40 px from foreground box // Done
}

// Scale factors for comedian headshots in ensembles
var ensemble_scale_factor= {
    2:37, // Two comedian ensemble
    3:30, // Three comedian
    4:25, // Four comedian
    5:25, // Five comedian
    6:25 // Six comedian
}

// Headshot background colors based on dow
var headshot_background_color = {
    "Monday":"be3538",
    "Tuesday":"7f66a1",
    "Wednesday":"d66fce",
    "Thursday":"4253bc",
    "Friday":"388f52",
    "Saturday":"e25f32",
    "Sunday":"f2c84f"
}

// Position dict used for placing ensemble comedians from center of canvas
var position_deltas = {
    2:[[250, -40], [-250, -40]], // two comedians
    3:[[350, 10], [0, 10], [-350, 10]], // three comedians
    4:[[172,102], [-172,102], [170,-177], [-170,-177]], // four comedians // Done
    5:[[340,102], [0,102], [-340,102], [172,-177], [-172,-177]], // five comedians // Done
    6:[[340,102], [0,102], [-340,102], [340,-177], [0,-177], [-340,-177]] // six comedians // Done
};

// Used to format nameplate font size // BE CAREFUL
var nameplate_map = {
    2:{10:15, 11:14, 12:13, 13:12, 14:11, 15:10, 16:10, 17:10, 18:10},
    3:{10:10, 11:10, 12:9.5, 13:9.5, 14:9, 15:8, 16:8, 17:7.5, 18:7},
    4:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5},
    5:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5},
    6:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5}
}

// Finds nameplace location
function find_nameplate_coords(ensemble_length, index, name_length, two_line) {
    // Converts num_of_comedians to location
    // Based off font size 10
    var nameplate_loc_map = {
        2:[[302,790],[780,790]],
        3:[[190,692],[540,692],[889,692]],
        4:[[370,570],[710,570],[370,858],[710,858]],
        5:[[200,570],[540,570],[880,570],[370,858],[710,858]],
        6:[[200,570],[540,570],[880,570],[199.5,856],[540,856],[880,856]]
    }

    var text_length_lb = 10;
    var text_length_ub = 18;
    // Lenght to delta map
    var nameplate_y_delta = { // text placement comes from origin 0,0 (increasing value moves text south)
        2:{10:5, 11:4, 12:1, 13:0, 14:-0.5, 15:-2, 16:-2, 17:-2, 18:-2},
        3:{10:-4, 11:-1, 12:-5, 13:-4, 14:-7, 15:-7.5, 16:-6, 17:-7.5, 18:-7.5},
        4:{10:-4, 11:-5, 12:-6.5, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5}, // Done
        5:{10:-4, 11:-5, 12:-7, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5}, // Done
        6:{10:-4, 11:-5, 12:-6.5, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5} // Done
    }
    
    var coords = nameplate_loc_map[ensemble_length][index];
    var x = coords[0];
    var two_line_delta = 22;
    if(!two_line){
        var effective_name_length = 0;
        if(name_length < text_length_lb) {effective_name_length = text_length_lb;}
        else if (name_length > text_length_ub) {effective_name_length = text_length_ub;}
        else{effective_name_length = name_length;}
        var y = coords[1] + nameplate_y_delta[ensemble_length][effective_name_length];
    } else {
        var y = coords[1] - two_line_delta; // adjusts y-coord
    } // if else

    return [x, y]
};// function 

// Generates PNG for picked show
function generate_post(doc, pick, pick_num) {
    // Document variables
    var doc_center_x = doc.width.as("px") / 2; // 540
    var doc_center_y = doc.height.as("px") / 2; // 540

    // Find all groups
    var headliner_group = doc.layerSets.getByName("Headliner");
    var hosted_by_group = doc.layerSets.getByName("Hosted-By");
    var secret_lineup_group = doc.layerSets.getByName("Secret-Lineup");
    var ensemble_group = doc.layerSets.getByName("Ensemble");
    var and_more_group = doc.layerSets.getByName("And-More");
    var month_day_group = doc.layerSets.getByName("Month-Day");
    var dow_group = doc.layerSets.getByName("Day-Of-The-Week");
    var favorite_show_group = doc.layerSets.getByName("Favorite-Show");
    var legend_group = doc.layerSets.getByName("Legend");
    var promo_group = legend_group.layerSets.getByName("Promo");
    var backgrounds_group = doc.layerSets.getByName("Backgrounds");

    // Hide all groups
    headliner_group.visible = false;
    secret_lineup_group.visible = false;
    ensemble_group.visible = false;
    month_day_group.visible = false;
    dow_group.visible = false;
    favorite_show_group.visible = false;
    legend_group.visible = false;
    promo_group.visible = false;
    backgrounds_group.visible = false;

    // Headliner
    if(pick.headliner || pick.album_recording){
        // Sets active layer to Headliner, puts comedians on top in PS layer hierarchy
        doc.activeLayer = doc.layers.getByName("Headliner");
        headliner_group.visible = true;
        // Updates name
        var name_layer = headliner_group.layers.getByName("Name");
        // name_layer.textItem.contents = pick.lineup[0]; // used person in lineup, a lot of 
        // artsits change the name of their shows to something more artistic
        name_layer.textItem.contents = pick.name;
        name_layer.textItem.position = [x_center_px, headliner_name_y];
        // Sets size of text
        if(name_layer.textItem.contents.length < showname_map_lb){
            name_layer.textItem.size = showname_map[showname_map_lb];
        } else if(name_layer.textItem.contents.length > showname_map_ub){
            name_layer.textItem.size = showname_map[showname_map_ub];
        } else {
            name_layer.textItem.size = showname_map[name_layer.textItem.contents.length];
        } // if
        name_layer.textItem.leading = name_layer.textItem.size;
        name_layer.textItem.justification = Justification.CENTER;
        // Updates body
        var body_layer = headliner_group.layers.getByName("Body");
        if(pick.album_recording){
            body_layer.textItem.contents = "Album Recording";
        } else {
            body_layer.textItem.contents = "Headliner Event";
        }
        body_layer.textItem.justification = Justification.CENTER;
        body_layer.textItem.position = [x_center_px, headliner_body_y];
        // Place comedian headshot
        var headshot_path = File(headshots_dir_path+pick.lineup[0]+".png");
        // alert(headshot.exists); // checks to see if headshot exists
        place_file(headshot_path); // places headshot as artLayer
        // var headshot = doc.layers.getByName(pick.lineup[0].toUpperCase());
        headshot = doc.activeLayer;
        headshot.move(headliner_group, ElementPlacement.INSIDE); // Moves heirarchy
        // headshot.remove(); // deletes layer
        headshot.resize(headliner_scale_factor, headliner_scale_factor, AnchorPosition.MIDDLECENTER);
        var headshot_bounds = headshot.bounds; // x0, y0, x1, x2
        headshot.translate(-(x_center_pt-headshot_bounds[0]), -(headliner_headshot_y-headshot_bounds[1]));
    } // if headliner

    // Secret lineup
    if(pick.secret_lineup){
        // Reveals layers
        secret_lineup_group.visible = true;
        for(var i = 0; i < secret_lineup_group.layers.length; i++){
            secret_lineup_group.layers[i].visible = true;
        } // for
        // Builds name
        var name_layer = secret_lineup_group.layers.getByName("Name");
        name_layer.textItem.leading = name_layer.textItem.size;
        var name_str = "";
        var line_str = "";
        var line_count = 1;
        // Builds name_str
        for(var i = 0; i < pick.name.split(" ").length; i++){
            if(line_str.length+pick.name.split(" ")[i].length+1 < secret_show_max_char){
                if(line_str != ""){
                    line_str += " ";
                } // if 
                line_str += pick.name.split(" ")[i];
            } else {
                name_str += line_str + "\r";
                line_str = pick.name.split(" ")[i];
                line_count += 1;
            } // if - else

            // Last element 
            if(i==pick.name.split(" ").length-1){
                name_str += line_str;
            } // if
        } // for
        name_layer.textItem.contents = name_str;
        if(line_count==1){
            name_layer.textItem.position = [x_center_px, secret_show_one_line_y];
        } else {
            name_layer.textItem.position = [x_center_px, secret_show_two_line_y];
        } // if
    } // if secret lineup

    // Hosted-by show
    if(pick.hosted_by){
        // Makes group visible
        hosted_by_group.visible = true;
        // Change Name
        name_layer = hosted_by_group.layers.getByName("Name");
        name_layer.visible = true;
        name_layer.textItem.contents = pick.name;
        // Makes headshot visible
        var headshot_group = hosted_by_group.layerSets.getByName("Headshot");
        headshot_group.visible = true;
        // Makes all layers visible
        for(var i = 0; i < hosted_by_group.layers.length; i++){
            hosted_by_group.layers[i].visible = true;
        }
        // Changes host name
        var host_name_str = pick.lineup[0].replace(" ", "\r") // Lineup's only member
        var host_name_layer = hosted_by_group.layers.getByName("Comedian-Name");
        host_name_layer.textItem.contents = host_name_str
        // Places host headshot
        // Places headshot
        // alert(pick.lineup[i]); // Prints target comedian's name
        try{
            var headshot_path = File(headshots_dir_path+pick.lineup[0].toUpperCase()+".png");
            place_file(headshot_path); // places headshot as artLayer
        } catch(e){
            var headshot_path = File(headshots_dir_path+"NOT FOUND.png");
            place_file(headshot_path); // places headshot as artLayer
        }
        var headshot = doc.activeLayer;
        headshot.move(headshot_group, ElementPlacement.INSIDE); // Moves heirarchy
        // Comedian resizings - resizing, centering order does not matter
        headshot.resize(headliner_scale_factor, headliner_scale_factor, AnchorPosition.MIDDLECENTER);
        // Centers headshot
        var delta_center_x = doc_center_x - (headshot.bounds[0] + (headshot.bounds[2] - headshot.bounds[0])/2);
        var delta_center_y = doc_center_y - (headshot.bounds[1] + (headshot.bounds[3] - headshot.bounds[1])/2);
        headshot.translate(-delta_center_x, -delta_center_y);
        // Translate headshot
        headshot.translate(260, 90);
    } // hosted-by

    // Ensemble
    if(pick.lineup.length > 1 && !pick.headliner &&! pick.roast_battle){
        ensemble_group.visible = true;
        // Effective length for more than 6 comedian lineups
        var effective_lineup_length = 0;
        if(pick.lineup.length > 6){effective_lineup_length = 6;}
        else {effective_lineup_length = pick.lineup.length;}
        // Build show name
        name_layer = ensemble_group.layers.getByName("Name");
        name_layer.visible = true;
        if(pick.name.length <= showname_map_lb){
            // If small ensemble show name
            name_layer.textItem.contents = pick.name;
            name_layer.textItem.leading = showname_map[showname_map_lb]; // Spacing between lines
            name_layer.textItem.size = showname_map[showname_map_lb];
            // name_layer.textItem.position = [x_center_px, ensemble_one_line_y[effective_lineup_length]];
            name_layer.textItem.position = ensemble_one_line_title_loc_map[effective_lineup_length];
        } else if(pick.name.length <= showname_map_ub) {
            // Two options: one-line name with reduced size ... or ... two-line name with smallest size
            // if(pick.name.length < showname_map_ub){
            // One-line name w/ smaller font size
            name_layer.textItem.contents = pick.name;
            name_layer.textItem.leading = showname_map[pick.name.length]; // Spacing between lines
            name_layer.textItem.size = showname_map[pick.name.length];
            // name_layer.textItem.position = [x_center_px, ensemble_one_line_y[effective_lineup_length]];
             name_layer.textItem.position = ensemble_one_line_title_loc_map[effective_lineup_length];
        } else {
             // Two-line name w/ smallest font
            var name_str = "";
            var line_str = "";
            for(var i=0; i<pick.name.split(" ").length; i++){
                if(line_str.length + pick.name.split(" ")[i].length + 1 <= showname_map_ub){
                    if(line_str != ""){
                        line_str += " ";
                    } // if
                    line_str += pick.name.split(" ")[i];
                } else {
                    name_str += line_str + "\r";
                    line_str = pick.name.split(" ")[i] + " "; // Reset line_str with return-key
                    // title_str += "\r" + pick.name.split(" ")[i];
                }// if-else
            } // for
            name_str += line_str; // end-case
            name_layer.textItem.contents = name_str; 
            name_layer.textItem.leading = showname_map[showname_map_ub]; // Spacing between lines
            name_layer.textItem.size = showname_map[showname_map_ub];
            // name_layer.textItem.position = [x_center_px, ensemble_two_line_y[effective_lineup_length]];
            name_layer.textItem.position = ensemble_two_line_title_loc_map[effective_lineup_length];
        } // if-else
        // Place comediens
        var lineups_group = ensemble_group.layerSets.getByName("Lineups-Premade");
        lineups_group.visible = true;
        // var num_of_comedians = pick.lineup.length;
        var length_group = lineups_group.layerSets.getByName("Length-"+effective_lineup_length.toString());
        length_group.visible = true;
        // Turns on And-More layer if needed
        if(pick.lineup.length >  6 || pick.and_more){
            and_more_group.visible = true;
            target_and_more = and_more_group.layerSets.getByName(effective_lineup_length.toString());
            target_and_more.visible = true;
        } // if
        // Stores nameplate locations
        // nameplate_coords = nameplate_loc_map[effective_lineup_length]
        // Selects headshot destination
        for(var i = 0; i < effective_lineup_length; i++){
            // Makes target comedian group visible
            var comedian_group = length_group.layerSets.getByName("Comedian-"+(i+1).toString());
            var nametag_group = comedian_group.layerSets.getByName("Nametag");
            var headshot_group = comedian_group.layerSets.getByName("Headshot");
            var hs_background_group = comedian_group.layerSets.getByName("Background");
            comedian_group.visible = true;
            nametag_group.visible = true;
            headshot_group.visible = true;
            hs_background_group.visible = true;
            // Places headshot
            // alert(pick.lineup[i]); // Prints target comedian's name
            try{
                var headshot_path = File(headshots_dir_path+pick.lineup[i].toUpperCase()+".png");
                place_file(headshot_path); // places headshot as artLayer
            } catch(e){
                var headshot_path = File(headshots_dir_path+"NOT FOUND.png");
                place_file(headshot_path); // places headshot as artLayer
            }
            var headshot = doc.activeLayer;
            headshot.move(headshot_group, ElementPlacement.INSIDE); // Moves heirarchy
            // Comedian resizings - resizing, centering order does not matter
            var factor = ensemble_scale_factor[effective_lineup_length];
            headshot.resize(factor, factor, AnchorPosition.MIDDLECENTER);
            // Centers headshot
            var delta_x = doc_center_x - (headshot.bounds[0] + (headshot.bounds[2] - headshot.bounds[0])/2);
            var delta_y = doc_center_y - (headshot.bounds[1] + (headshot.bounds[3] - headshot.bounds[1])/2);
            headshot.translate(-delta_x, -delta_y);
            // Translate headshot
            headshot.translate(-position_deltas[effective_lineup_length][i][0], -position_deltas[effective_lineup_length][i][1]);
            // Change background color
            hs_background = hs_background_group.layers.getByName("Fill");
            doc.activeLayer = hs_background;
            var sColor =  new SolidColor;
            sColor.rgb.hexValue = headshot_background_color[pick.day_of_week];
            set_fill(sColor);
            // Update comedian name
            var comedian_name = nametag_group.layers.getByName("Name");
            var two_line = false; 
            // Builds comedian name string
            if (pick.lineup[i].length < 18){
                comedian_name.textItem.contents = pick.lineup[i];
            } else {
                var comedian_name_str = "";
                var first_last = pick.lineup[i].split(" ");
                comedian_name_str = first_last[0] + "\r"; // ie. Ethan Simmons-Patterson, Ashely Austin Morris
                for(var subname = 1; subname<=first_last.length-1; subname++){
                    comedian_name_str += first_last[subname]
                    if(subname!=first_last.length){comedian_name_str+= " ";}
                } // for, adds surname
                two_line = true;
                comedian_name.textItem.contents = comedian_name_str
            } // if else 

            // Resize comedian name
            if (pick.lineup[i].length < nameplate_map_lb){
                comedian_name.textItem.size = nameplate_map[effective_lineup_length][nameplate_map_lb]
            } else if (pick.lineup[i].length > nameplate_map_ub) {
                comedian_name.textItem.size = nameplate_map[effective_lineup_length][nameplate_map_ub]
            } else {
                 comedian_name.textItem.size = nameplate_map[effective_lineup_length][pick.lineup[i].length]
            }
            comedian_name.textItem.leading = comedian_name.textItem.size
            comedian_name.textItem.position = find_nameplate_coords(effective_lineup_length, i, pick.lineup[i].length, two_line);
      } // for, headshot locations
    } // if lineup length > 1

    if(pick.roast_battle){
        generate_roast_battle_post(doc, pick);
    }// if

    // Month-Day
    month_day_group.visible = true;
    var month_day_layer = month_day_group.layers.getByName(pick.day_of_week);
    month_day_layer.textItem.contents = pick.month_day;
    month_day_layer.visible = true;

    // Day Of Week
    dow_group.visible = true;
    var dow_layer = dow_group.layers.getByName(pick.day_of_week);
    dow_layer.textItem.contents = pick.day_of_week;
    dow_layer.visible = true;

    // Favorite show
    if (pick.favorite_show){
        for(var i = 0; i < favorite_show_group.layers.length; i++){
            favorite_show_group.layers[i].visible = true;
        } // for
        for(var i = 0; i < favorite_show_group.layerSets.length; i++){
            favorite_show_group.layerSets[i].visible = true;
        } // for
        favorite_show_group.visible = true;
    } // if

    // Legend
    legend_group.visible = true;
    // Venue
    var venue_layer = legend_group.layers.getByName("Venue"); // limit 20 char
    venue_layer.textItem.contents = pick.venue;
    venue_layer.visible = true;
    // Time-Price 
    var time_price_layer = legend_group.layers.getByName("Time-Price");
    var price_str = null;
    if(pick.price != null){
        if(pick.price != "0") {
            price_str = "$" + pick.price;
        }
        else{
            price_str = "FREE";
        } // if-else
    } else {
        alert(pick.name + " : price not given.")
        return;
        // var idquit = charIDToTypeID( "quit" );
        // executeAction( idquit, undefined, DialogModes.ALL ); // quits App
    } // if-else 
    time_price_layer.textItem.contents = pick.time + "   " + price_str;
    time_price_layer.visible = true;
    // Time
    // time_layer = legend_group.layers.getByName("Time");
    // time_layer.textItem.contents = pick.time;
    // time_layer.visible = true;
    // Price
    // price_layer = legend_group.layers.getByName("Price");
    // if(pick.price != null){
    //     if(pick.price != "0" ) {price_layer.textItem.contents = "$" + pick.price;}
    //     else{ price_layer.textItem.contents = "FREE"; }
    // } else {
    //     alert(pick.name+ " : price not given.")
    //     return;
    //     // var idquit = charIDToTypeID( "quit" );
    //     // executeAction( idquit, undefined, DialogModes.ALL ); // quits App
    // } // if-else 
    // price_layer.visible = true;
    // Comment Section
    comment_layer = legend_group.layers.getByName("Comment");
    comment_str = "";
    // Roast Battle
    // if(pick.roast_battle){
    //     if(comment_str){comment_str += ", "}
    //     comment_str += "Roast Battle";
    // }
    // Comment field
    if(pick.comment && pick.comment!="None"){
        if(comment_str){comment_str += ", "}
        comment_str += pick.comment;
    }
    // Two drink min
    if(pick.two_drink_min){
        if(comment_str){comment_str += ", "}
        comment_str += "Two Drink Min.";
    }
    comment_layer.textItem.contents = comment_str
    comment_layer.visible = true;
    // Logo
    logo_layer = legend_group.layers.getByName("Logo");
    logo_layer.visible = true;
    // Promo
    for(var i = 0; i < promo_group.layers.length; i++){
        promo_group.layers[i].visible = true;
    } // for
    promo_code_layer = promo_group.layers.getByName("Promo-Code");
    if(pick.promo && pick.promo != "None"){
        promo_code_layer.textItem.contents = pick.promo;
    } else {
        // promo_code_layer.textItem.content = "";
        promo_code_layer.visible = false;
    } // if
    promo_group.visible = true;

    // Backgrounds
    var background_group = doc.layerSets.getByName("Backgrounds");
    background_group.visible = true;
    var background_layer = background_group.layers.getByName(pick.day_of_week);
    background_layer.visible = true;

    // Build Date for Filename
    var date_data = pick.date.split("-");
    var filename_date = "";
    for(var j = 0; j < date_data.length; j++) {
        filename_date += date_data[j];
    } // for

    // Save PNG
    save(doc, filename_date, num_to_alpha[pick_num]);

}; // function generatePick

// // Places file at path function
// function place_file(abs_path) {  
//     var desc21 = new ActionDescriptor();  
//     desc21.putPath( charIDToTypeID('null'), new File(abs_path) );  
//     desc21.putEnumerated( charIDToTypeID('FTcs'), charIDToTypeID('QCSt'), charIDToTypeID('Qcsa') );  
//     var desc22 = new ActionDescriptor();  
//     desc22.putUnitDouble( charIDToTypeID('Hrzn'), charIDToTypeID('#Pxl'), 0.000000 );  
//     desc22.putUnitDouble( charIDToTypeID('Vrtc'), charIDToTypeID('#Pxl'), 0.000000 );  
//     desc21.putObject( charIDToTypeID('Ofst'), charIDToTypeID('Ofst'), desc22 );  
//     executeAction( charIDToTypeID('Plc '), desc21, DialogModes.NO );  
// }; // function place_file

// // Saving function
// function savePNG(date, serial){
//     var doc = app.activeDocument;
//     // Relative to open PS session
//     var file = new File(doc.path + "/../Posted/" + date + "_" + serial + ".png");
//     var save_opts = new PNGSaveOptions();
//     doc.saveAs(file, save_opts, true);
// }; // function savePNG

/* Reset PS
function resetPS(doc, pick){
    // Find all groups
    var headliner_group = doc.layerSets.getByName("Headliner");
    var hosted_by_group = doc.layerSets.getByName("Hosted-By");
    var secret_lineup_group = doc.layerSets.getByName("Secret-Lineup");
    var ensemble_group = doc.layerSets.getByName("Ensemble");
    var and_more_group = doc.layerSets.getByName("And-More");
    var lineup_group = ensemble_group.layerSets.getByName("Lineups-Premade");
    var month_day_group = doc.layerSets.getByName("Month-Day");
    var dow_group = doc.layerSets.getByName("Day-Of-The-Week");
    var favorite_show_group = doc.layerSets.getByName("Favorite-Show");
    var legend_group = doc.layerSets.getByName("Legend");
    var promo_group = legend_group.layerSets.getByName("Promo");
    var backgrounds_group = doc.layerSets.getByName("Backgrounds");

    // Hide all groups
    headliner_group.visible = false;
    hosted_by_group.visible = false;
    secret_lineup_group.visible = false;
    ensemble_group.visible = false;
    lineup_group.visible = false;
    month_day_group.visible = false;
    dow_group.visible = false;
    favorite_show_group.visible = false;
    legend_group.visible = false;
    promo_group.visible = false;
    backgrounds_group.visible = false;

    // Effective length
    var effective_lineup_length = 0;
    if(pick){
        if(pick.lineup.length > 6){ effective_lineup_length = 6;}
        else{effective_lineup_length = pick.lineup.length;}
    }

    // Hide all headliner layers
    // if(pick.headliner) {
    if(pick){
        if(pick.headliner){
            var headshot = headliner_group.layers.getByName(pick.lineup[0].toUpperCase());
            headshot.remove(); // deletes layer
        } // if
    } // if

    // Hides all hosted_by layers
    if(pick){
        if(pick.hosted_by){
            var headshot_group = hosted_by_group.layerSets.getByName("Headshot");
            for(var i = 0; i<hosted_by_group.layers.length; i++){
                hosted_by_group.layers[i].visible = false;
            } // for
            var headshot_group_length = headshot_group.layers.length;
            for(var i=0; i<headshot_group_length; i++){
                headshot_group.layers[0].remove();
            }
        } // if
    } // if 

    // Hide all secret lineup layers
    if(pick){
        if(pick.secret_lineup) {
            for (var i = 0; i < month_day_group.layers.length; i++) {
                month_day_group.layers[i].visible = false;
            } // for
        } // if
    } // if

    // Hide ensemble group layrs
    for(var i = 0; i<ensemble_group.layers.length; i++){
        ensemble_group.layers[i].visible = false;
    } // for

    // Hides and-more group
    if(and_more_group.visible){
        and_more_group.visible = false;
    } // if

    // Hide lineups premade
    for(var i = 0; i<lineup_group.layers.length; i++){ // may not need
        lineup_group.layers[i].visible = false;
    } // for

    // Hide ensemble layers
    if(pick){
        if(effective_lineup_length > 1 && !pick.headliner){
            var length_group = lineup_group.layerSets.getByName("Length-"+effective_lineup_length.toString());
            for(var i = 1; i<length_group.layerSets.length+1; i++){ // Hides Comedien-* layers
                var comedian_group = length_group.layerSets.getByName("Comedian-"+i.toString());
                comedian_group.visible = false;
                for(var j = 0; j<comedian_group.length; j++){
                    comedian_group.layerSets[j].visible = false; // Hides Nametag, Headshot, Background              
                } // for
            } // for
        } // if
    } // if

    // Hides month_day layers
    for (var i = 0; i < month_day_group.layers.length; i++) {
        month_day_group.layers[i].visible = false;
    } // for

    // Hide dow layers
    for (var i = 0; i < dow_group.layers.length; i++) {
        dow_group.layers[i].visible = false;
    } // for

    // Hide favorite_show layers
    for (var i = 0; i < favorite_show_group.layers.length; i++) {
        favorite_show_group.layers[i].visible = false;
    } // for
    for (var i = 0; i < favorite_show_group.layerSets.length; i++) {
        favorite_show_group.layerSets[i].visible = false;
    } // for
    
     // Hide legend layers
    for (var i = 0; i < legend_group.layers.length; i++) {
        legend_group.layers[i].visible = false;
    } // for
    // Hide promo layers
    for (var i = 0; i < promo_group.layers.length; i++) {
        promo_group.layers[i].visible = false;
    } // for

    // Hide all premade lineups
    for(var i=2; i<lineup_group.layerSets.length+2; i++){
        var target_length_group = lineup_group.layerSets.getByName("Length-"+i.toString());
        target_length_group.visible = false;
        // Remove any existing headshots
        for(var j = 1; j<target_length_group.layerSets.length+1; j++){
            var target_comedian_group = target_length_group.layerSets.getByName("Comedian-"+j.toString());
            var target_headshot_group = target_comedian_group.layerSets.getByName("Headshot");
            var times = target_headshot_group.layers.length;
            for(var k = 0; k<times; k++){
                target_headshot_group.layers[0].remove();
            } // for
        } // for
    } // for

    // Hide backgrounds layers
    for (var i = 0; i < backgrounds_group.layers.length; i++) {
        backgrounds_group.layers[i].visible = false;
    } // for
} 
// function resetPS
*/ 

// Main function to generate PNGs
(function main() {
    // Load Daily Picks JSON generated by Main.py
    var input_date = prompt("Target date json:", "<date>");
    var target_path = picks_dir_path+input_date+".json";
    // var rel_path = "../Daily\ Outputs/Json/Picks/template_dev.json";
    var daily_picks = load_json(target_path);

    // Store open document
    var doc = app.activeDocument;

    // Sets doc parameters
    // var userRulerUnits = app.preferences.rulerUnits; // Save user ruler units
    // var userTypeUnits = app.preferences.typeUnits; // Save user type units
    app.preferences.rulerUnits = Units.PIXELS;
    app.preferences.typeUnits = TypeUnits.POINTS;

    // Resets to blank doc
    reset(doc);

    // Generates PS PNGs
    for (var i = 0; i < daily_picks.length; i++){
        var pick = daily_picks[i];

        // Generate pick
        generate_post(doc, pick, i);

        // Resets for next pick
        if(input_date == "test"){
            return;
        } else{
            reset(doc, pick);
        } // if
    } //for

})(); // Main function