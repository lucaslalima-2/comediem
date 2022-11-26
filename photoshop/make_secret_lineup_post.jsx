/*
Generates secret lineup post
    - Used for Don't Tell Comedy Shows, etc.
*/

// Global variables
var secret_show_one_line_y = 473; // 30 px from "Secret Lineup"
var secret_show_two_line_y = 348; // 30 px from "Secret Lineup"
var secret_show_max_char = 13; // secret show max characters in line

function generate_secret_lineup_post(doc, pick){
    // Reveals layers
    var secret_lineup_group = doc.layerSets.getByName("Secret-Lineup");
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

    // Placement
    if(line_count==1){
        name_layer.textItem.position = [x_center_px, secret_show_one_line_y];
    } else {
        name_layer.textItem.position = [x_center_px, secret_show_two_line_y];
    } // if
} // function