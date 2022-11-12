/*
Saves PNG after session is updated
*/

// Place comedians function
function place_headshots(doc, pick){
    // Determines type of post & effective_lineup_length
    if(pick.roast_battle){
        var effective_lineup_length = Math.min(pick.lineup.length, 4);
        var target_post_group = doc.layerSets.getByName("Roast-Battle");
    }else{
        var effective_lineup_length = Math.min(pick.lineup.length, 6);
    } // if-else

    // Gets length_group
    var length_group = target_post_group.layerSets.getByName("Length-"+effective_lineup_length.toString());
    length_group.visible = true;

    // Turns on And-More group
    if(pick.lineup.length >  6 || pick.and_more){
        var and_more_group = doc.layerSets.getByName("And-More");
        and_more_group.visible = true
        // Determines location of and_more group sticker
        if(!pick.roast_battle){
            target_and_more = and_more_group.layerSets.getByName(effective_lineup_length.toString());
            target_and_more.visible = true;
        }else{
            target_and_more = and_more_group.layerSets.getByName("Roast-Battle");
            target_and_more.visible = true;
        } // if-else 
    } // if

    // Stores nameplate locations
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
    //     var headshot = doc.activeLayer;
    //     headshot.move(headshot_group, ElementPlacement.INSIDE); // Moves heirarchy
    //     // Comedian resizings - resizing, centering order does not matter
    //     var factor = ensemble_scale_factor[effective_lineup_length];
    //     headshot.resize(factor, factor, AnchorPosition.MIDDLECENTER);
    //     // Centers headshot
    //     var delta_x = doc_center_x - (headshot.bounds[0] + (headshot.bounds[2] - headshot.bounds[0])/2);
    //     var delta_y = doc_center_y - (headshot.bounds[1] + (headshot.bounds[3] - headshot.bounds[1])/2);
    //     headshot.translate(-delta_x, -delta_y);
    //     // Translate headshot
    //     headshot.translate(-position_deltas[effective_lineup_length][i][0], -position_deltas[effective_lineup_length][i][1]);
    //     // Change background color
    //     hs_background = hs_background_group.layers.getByName("Fill");
    //     doc.activeLayer = hs_background;
    //     var sColor =  new SolidColor;
    //     sColor.rgb.hexValue = headshot_background_color[pick.day_of_week];
    //     set_fill(sColor);
    //     // Update comedian name
    //     var comedian_name = nametag_group.layers.getByName("Name");
    //     var two_line = false; 
    //     // Builds comedian name string
    //     if (pick.lineup[i].length < 18){
    //         comedian_name.textItem.contents = pick.lineup[i];
    //     } else {
    //         var comedian_name_str = "";
    //         var first_last = pick.lineup[i].split(" ");
    //         comedian_name_str = first_last[0] + "\r"; // ie. Ethan Simmons-Patterson, Ashely Austin Morris
    //         for(var subname = 1; subname<=first_last.length-1; subname++){
    //             comedian_name_str += first_last[subname]
    //             if(subname!=first_last.length){comedian_name_str+= " ";}
    //         } // for, adds surname
    //         two_line = true;
    //         comedian_name.textItem.contents = comedian_name_str
    //     } // if else 

    //     // Resize comedian name
    //     if (pick.lineup[i].length < nameplate_map_lb){
    //         comedian_name.textItem.size = nameplate_map[effective_lineup_length][nameplate_map_lb]
    //     } else if (pick.lineup[i].length > nameplate_map_ub) {
    //         comedian_name.textItem.size = nameplate_map[effective_lineup_length][nameplate_map_ub]
    //     } else {
    //         comedian_name.textItem.size = nameplate_map[effective_lineup_length][pick.lineup[i].length]
    //     }
    //     comedian_name.textItem.leading = comedian_name.textItem.size
    //     comedian_name.textItem.position = find_nameplate_coords(effective_lineup_length, i, pick.lineup[i].length, two_line);
    //     } // for, headshot locations

}; // function format_name