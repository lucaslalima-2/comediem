/*
Makes Roast Battle Post
*/

// Global variables
// Scale factors for headshot
var headshot_scale_factor_map = {
    4:25
}

// Position deltas after headshots are centered
var headshot_position_deltas = {
    4:[[-242,-142], [242,-142], [-242,142], [242,142]], // four comedians // Done
}

// Sets nameplate fontsize
var nameplate_font_size_map ={
    2:{10:15, 11:14, 12:13, 13:12, 14:11, 15:10, 16:10, 17:10, 18:10},
    3:{10:10, 11:10, 12:9.5, 13:9.5, 14:9, 15:8, 16:8, 17:7.5, 18:7},
    4:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5},
    5:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5},
    6:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5}
}

var nameplate_font_size_map_lb = 10;
var nameplate_font_size_map_ub = 18;

// Finds nameplace location
function move_nameplate_text(ensemble_length, index, name_length, two_line) {
    // Converts num_of_comedians to location
    // Based off font size 10
    var nameplate_loc_map = {
        2:[[0,0],[0,0]], // unused
        3:[[0,0],[0,0],[0,0]], // unused
        4:[[298,530],[783,530],[298,808],[783,808]],
        5:[[0,0],[0,0],[0,0],[0,0],[0,0]], // unused
        6:[[0,0],[0,0],[0,0],[0,0],[0,0],[0,0]] // unused
    }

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
    var two_line_delta = 23;
    var text_length_lb = 10;
    var text_length_ub = 18;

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

// Place comedians function
function generate_roast_battle_post(doc, pick){
    // Useful variables
    var doc_center_x = doc.width.as("px") / 2; // 540
    var doc_center_y = doc.height.as("px") / 2; // 540
    
    // Makes roast_battle layers visible
    var roast_battle_group = doc.layerSets.getByName("Roast-Battle");
    roast_battle_group.visible = true;

    // Sets name
    var name_layer = roast_battle_group.layers.getByName("Name");
    name_layer.visible = true;
    name_layer.textItem.contents = pick.name;

    // Determines effective_lineup_length
    var effective_lineup_length = Math.min(pick.lineup.length, 4);

    // // Gets length_group
    // var length_group = roast_battle_group.layerSets.getByName("Length-"+effective_lineup_length.toString());
    // length_group.visible = true;

    // Turns on And-More group
    if(pick.lineup.length >  6 || pick.and_more){
        var and_more_group = doc.layerSets.getByName("And-More");
        and_more_group.visible = true
        roast_battle_and_more = and_more_group.layerSets.getByName("Roast-Battle");
        roast_battle_and_more.visible = true;
        for(var j=0; j<roast_battle_and_more.layers.length; j++){
            roast_battle_and_more.layers[j].visible = true;
        }//for
    } // if

    // For 4+ Roast Battle lineup
    var premade_lineup_group = roast_battle_group.layerSets.getByName("Lineups-Premade");
    premade_lineup_group.visible = true;

    if(effective_lineup_length==4){
        var target_lineup_group = premade_lineup_group.layerSets.getByName("Length-4");
        target_lineup_group.visible = true;
        var graphics_group = target_lineup_group.layerSets.getByName("Graphics");
        graphics_group.visible = true;
        
        // Reveals graphics (boxing gloves)
        for(var i=0; i<graphics_group.layers.length; i++){
            graphics_group.layers[i].visible = true;
        } // for
        
        // Reveals undercard if necessary
        if(pick.lineup.length>4){
            var undercard_group = target_lineup_group.layers.getByName("Undercard-Lineup");
            undercard_group.visible = true;
            undercard_group.textItem.contents = pick.lineup[4] + " vs. " + pick.lineup[5];
        } // if
    } // if 

    // Selects headshot destinations
    for(var i = 0; i < effective_lineup_length; i++){
        // Makes target comedian group visible
        var comedian_group = target_lineup_group.layerSets.getByName("Comedian-"+(i+1).toString());
        var nametag_group = comedian_group.layerSets.getByName("Nametag");
        var headshot_group = comedian_group.layerSets.getByName("Headshot");
        var hs_background_group = comedian_group.layerSets.getByName("Background");
        comedian_group.visible = true;
        nametag_group.visible = true;
        headshot_group.visible = true;
        hs_background_group.visible = true;

        // Reveal nametag_group
        for(var j=0; j<nametag_group.layers.length; j++){
            nametag_group.layers[j].visible = true;
        }

        // Places headshot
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
        var factor = headshot_scale_factor_map[effective_lineup_length];
        headshot.resize(factor, factor, AnchorPosition.MIDDLECENTER);
        // Centers headshot
        var delta_x = doc_center_x - (headshot.bounds[0] + (headshot.bounds[2] - headshot.bounds[0])/2);
        var delta_y = doc_center_y - (headshot.bounds[1] + (headshot.bounds[3] - headshot.bounds[1])/2);
        headshot.translate(-delta_x, -delta_y);
        // Translate headshot
        headshot.translate(headshot_position_deltas[effective_lineup_length][i][0], headshot_position_deltas[effective_lineup_length][i][1]);
    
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
        if (pick.lineup[i].length < nameplate_font_size_map_lb){
            comedian_name.textItem.size = nameplate_font_size_map[effective_lineup_length][nameplate_font_size_map_lb];
        } else if (pick.lineup[i].length > nameplate_font_size_map_ub) {
            comedian_name.textItem.size = nameplate_font_size_map[effective_lineup_length][nameplate_font_size_map_ub]
        } else {
            comedian_name.textItem.size = nameplate_font_size_map[effective_lineup_length][pick.lineup[i].length]
        }
        comedian_name.textItem.leading = comedian_name.textItem.size
        comedian_name.textItem.position = move_nameplate_text(effective_lineup_length, i, pick.lineup[i].length, two_line);
    } // for, headshot locations
    return;
}; // function format_name