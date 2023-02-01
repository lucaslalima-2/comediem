/*
Makes Headliner Post
    - Also Album Recordings' posts
*/

// Global Variables
var headshots_dir_path = "~/Desktop/Comediem/library/graphics/posts/comedian_headshots/"; // path to headshots
var headliner_scale_factor = 40;
var x_center_px = 540; // center of 1080x1080 doc
var headliner_name_y = 287; // 30 px above healinder body
var headliner_headshot_y = 419; // 30 px below "Headliner Show"
var headliner_body_y = 388; // 30 px below headliner name

var showname_map_lb = 13; // lb of showname_map
var showname_map_ub = 18; // ub of showname_map
headliner_two_line_title_loc_map = [x_center_px, 200]
// Font sizes for show name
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

// Headliner
function generate_headliner_post(doc, pick){
    // Finds center of doc
    var doc_center_x = doc.width.as("px") / 2; // 540
    var doc_center_y = doc.height.as("px") / 2; // 540
    
    // Sets active layer to Headliner
    var headliner_group = doc.layerSets.getByName("Headliner");
    // doc.activeLayer = doc.layers.getByName("Headliner");
    headliner_group.visible = true;

    var headshot_group = headliner_group.layerSets.getByName("Headshot");
    headshot_group.visible = true;
    
    // Updates name
    // Comedians sometimes name show after something more artistic
    var name_layer = headliner_group.layers.getByName("Name");
    name_layer.textItem.contents = pick.name;
    name_layer.textItem.position = [x_center_px, headliner_name_y];
    name_layer.visible = true;
    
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

    // Determines number of lines used for name
    if(pick.name.length < showname_map_ub){
        // use one line
        name_layer.textItem.contents = pick.name;
    } else {
        name_str = "";
        line_str = "";
        line_count = 1 
        for(var i=0; i<pick.name.split(" ").length; i++){
            if(line_str.length + pick.name.split(" ")[i].length + 1 <= showname_map_ub){
                if(line_str != ""){ line_str += " ";} // if
                line_str += pick.name.split(" ")[i];
            } else {
                name_str += line_str + "\r";
                line_str = pick.name.split(" ")[i]; // Reset line_str with return-key
                line_count += 1
            }// if-else
        }// for
        name_str += line_str; // end-case
        name_layer.textItem.contents = name_str; 
        name_layer.textItem.leading = showname_map[showname_map_ub];
        name_layer.textItem.size = showname_map[showname_map_ub];
        name_layer.textItem.position = headliner_two_line_title_loc_map;
        if(line_count==3){
            name_layer.textItem.leading = 16;
            name_layer.textItem.size = 16;
            name_layer.textItem.position = [x_center_px ,150];
        }// if
    } // if-else
    
    // Updates body
    var body_layer = headliner_group.layers.getByName("Body");
    if(pick.album_recording){
        body_layer.textItem.contents = "Album Recording";
    } else {
        body_layer.textItem.contents = "Headliner Event";
    } // if
    body_layer.textItem.justification = Justification.CENTER;
    body_layer.textItem.position = [x_center_px, headliner_body_y];
    body_layer.visible = true;
    
    // Place comedian headshot
    var headshot_path = File(headshots_dir_path+pick.lineup[0]+".png");
    place_file(headshot_path); // places headshot as artLayer
    headshot = doc.activeLayer;
    headshot.resize(headliner_scale_factor, headliner_scale_factor, AnchorPosition.MIDDLECENTER);
    headshot.move(headshot_group, ElementPlacement.INSIDE); // Moves heirarchy
    
    // Centers headshot
    var delta_center_x = doc_center_x - (headshot.bounds[0] + (headshot.bounds[2] - headshot.bounds[0])/2);
    var delta_center_y = doc_center_y - (headshot.bounds[1] + (headshot.bounds[3] - headshot.bounds[1])/2);
    headshot.translate(-delta_center_x, -delta_center_y);
    
    // Move to headliner headshot position
    headshot.translate(0, 100)
    return;
} // if headliner
