/*
Generates ensemble post
    -ie. 2, 3, 4, 5, 6 or more length lineups
*/

// Global Variables
var headshots_dir_path = "~/Desktop/Comediem/library/graphics/posts/comedian_headshots/"; // path to headshots
var showname_map_lb = 13; // lb of showname_map
var showname_map_ub = 18; // ub of showname_map
var nameplate_map_lb = 10;
var nameplate_map_ub = 18;
var x_center_px = 540; // center of 1080x1080 doc
var y_center_px = 540; // center of 1080x1080 doc

// Used to format show name in posts
var showname_map = {
    13:30,
    14:29,
    15:28,
    16:27,
    17:26,
    18:23,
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

// Scale factors for comedian headshots in ensembles
var ensemble_scale_factor= {
    2:37, // Two comedian ensemble
    3:30, // Three comedian
    4:25, // Four comedian
    5:25, // Five comedian
    6:25 // Six
}

var ensemble_two_line_title_loc_map = {
    2:[x_center_px, 254], // Two comedians, 60 px from foreground box
    3:[x_center_px, 235], // Three comedians ensemble 80 px from foreground box // Done
    4:[x_center_px, 187], // Four comedians // Done
    5:[x_center_px, 187], // Five comedian ensemble 40 px from foreground box // Done
    6:[x_center_px, 187] // Six comedian ensemble 40 px from foreground box // Done
}

var ensemble_three_line_title_loc_map = {
    3:[x_center_px, 190], // Three comedians
    4:[x_center_px, 150], // Four comedians
    5:[x_center_px, 150], // Five comedians
    6:[x_center_px, 150] // Six comedians 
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
    3:{10:10, 11:10, 12:9.5, 13:9.5, 14:8.5, 15:8, 16:7.75, 17:7.5, 18:7},
    4:{10:9, 11:9, 12:8, 13:7.5, 14:7.25, 15:6.75, 16:6.5, 17:6, 18:5.5},
    5:{10:9, 11:9, 12:8, 13:7.5, 14:7, 15:7, 16:6.5, 17:6, 18:5.5},
    6:{10:9, 11:9, 12:8, 13:7.25, 14:7.25, 15:6.75, 16:6.5, 17:6, 18:5.5}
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
        3:{10:-5, 11:-5, 12:-5, 13:-4, 14:-7, 15:-7.5, 16:-7, 17:-7.5, 18:-7.5},
        4:{10:-4.5, 11:-5, 12:-7, 13:-6.75, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5}, // Done
        5:{10:-5, 11:-5, 12:-7, 13:-7, 14:-8, 15:-7.25, 16:-9, 17:-8.75, 18:-7.5}, // Done
        6:{10:-4, 11:-5, 12:-6.5, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-8.75, 18:-7.5} // Done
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

// Function
function generate_ensemble_post(doc, pick){
    // Document variables
    var doc_center_x = doc.width.as("px") / 2; // 540
    var doc_center_y = doc.height.as("px") / 2; // 540

    // Reveal layers
    var ensemble_group = doc.layerSets.getByName("Ensemble");
    ensemble_group.visible = true;
    var and_more_group = doc.layerSets.getByName("And-More");
    
    // Effective length for more than 6 comedian lineups
    var effective_lineup_length = 0;
    if(pick.lineup.length > 6){
        effective_lineup_length = 6;
    }
    else {
        effective_lineup_length = pick.lineup.length;
    } // if

    // Turns on And-More layer if needed
    if(pick.lineup.length >  6 || pick.and_more){
        and_more_group.visible = true;
        target_and_more = and_more_group.layerSets.getByName(effective_lineup_length.toString());
        target_and_more.visible = true;
        // Turn on target_and_more layets
        for(var i=0; i<target_and_more.layers.length;i++){
            target_and_more.layers[i].visible = true;
        }// for
    } // if

    // Build show name
    name_layer = ensemble_group.layers.getByName("Name");
    name_layer.visible = true;
    if(pick.name.length <= showname_map_lb){
        // If small ensemble show name
        name_layer.textItem.contents = pick.name;
        name_layer.textItem.leading = showname_map[showname_map_lb]; // Spacing between lines
        name_layer.textItem.size = showname_map[showname_map_lb];
        name_layer.textItem.position = ensemble_one_line_title_loc_map[effective_lineup_length];
    } else if(pick.name.length <= showname_map_ub) {
        // Two options: one-line name with reduced size ... or ... two-line name with smallest size
        // One-line name w/ smaller font size
        name_layer.textItem.contents = pick.name;
        name_layer.textItem.leading = showname_map[pick.name.length];
        name_layer.textItem.size = showname_map[pick.name.length];
        name_layer.textItem.position = ensemble_one_line_title_loc_map[effective_lineup_length];
    } else {
        // Two-line name w/ smallest font
        var name_str = "";
        var line_str = "";
        var line_count = 1;
        for(var i=0; i<pick.name.split(" ").length; i++){
            if(line_str.length + pick.name.split(" ")[i].length + 1 <= showname_map_ub){
                if(line_str != ""){
                    line_str += " ";
                } // if
                line_str += pick.name.split(" ")[i];
            } else {
                name_str += line_str + "\r";
                line_count += 1
                line_str = pick.name.split(" ")[i]; // Reset line_str with return-key
            }// if-else
        } // for
        name_str += line_str; // end-case
        name_layer.textItem.contents = name_str; 
        if(line_count==2){
            name_layer.textItem.position = ensemble_two_line_title_loc_map[effective_lineup_length];
            name_layer.textItem.size = showname_map[showname_map_ub];
            name_layer.textItem.leading = showname_map[showname_map_ub];
        }
        if(line_count==3){
            name_layer.textItem.position = ensemble_three_line_title_loc_map[effective_lineup_length];
            name_layer.textItem.size = showname_map[showname_map_ub] - 7; // quick fix for 3 liner showname
            name_layer.textItem.leading = showname_map[showname_map_ub] - 7;
        }
    } // if-else

    // Place comediens
    var lineups_group = ensemble_group.layerSets.getByName("Lineups-Premade");
    lineups_group.visible = true;
    var length_group = lineups_group.layerSets.getByName("Length-"+effective_lineup_length.toString());
    length_group.visible = true;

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

        // Reveals nametag layers
        for(var j=0; j<nametag_group.layers.length; j++){
            nametag_group.layers[j].visible = true;
        }// for

        // Edits name for apostrophes
        var c_name = pick.lineup[i].replace("\u2019", "'");

        // Places headshot
        try{
            // var headshot_path = File(headshots_dir_path+pick.lineup[i].toUpperCase()+".png");
            var headshot_path = File(headshots_dir_path+c_name.toUpperCase()+".png");
            place_file(headshot_path); // places headshot as artLayer
        } catch(e){
            var headshot_path = File(headshots_dir_path+"NOT FOUND.png");
            place_file(headshot_path); // places headshot as artLayer
        } // try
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
        // sColor.rgb.hexValue = headshot_background_color[pick.day_of_week]; // changed for final post
        // set_fill(sColor);
        
        // Update comedian name
        var comedian_name = nametag_group.layers.getByName("Name");
        var two_line = false; 
        
        // Builds comedian name string
        if (pick.lineup[i].length < 18){
            // comedian_name.textItem.contents = pick.lineup[i];
            comedian_name.textItem.contents = pick.lineup[i].replace("\u2019", "'");
        } else {
            var comedian_name_str = "";
            var first_last = pick.lineup[i].split(" ");
            comedian_name_str = first_last[0] + "\r"; // ie. Ethan Simmons-Patterson, Ashely Austin Morris
            for(var subname = 1; subname<=first_last.length-1; subname++){
                comedian_name_str += first_last[subname]
                if(subname!=first_last.length){comedian_name_str+= " ";}
            } // for, adds surname
            two_line = true;
            // comedian_name.textItem.contents = comedian_name_str
            comedian_name.textItem.contents = comedian_name_str.replace("\u2019","'")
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
} // function