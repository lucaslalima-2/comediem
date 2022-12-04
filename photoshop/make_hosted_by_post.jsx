/*
Generates hosted_by post.
    - ie. Baby Shower Comedy (Tobin Miller), Momma's Boy Comedy (Jared Schwartz), etc.
*/

// Global variables
var headshots_dir_path = "~/Desktop/Comediem/library/graphics/posts/comedian_headshots/"; // path to headshots
var hosted_by_headshot_delta_x = 260;
var hosted_by_headshot_delta_y = 90;
var headliner_scale_factor = 40;

// Function
function generate_hosted_by_post(doc, pick){
    // Position variables
    var doc_center_x = doc.width.as("px") / 2; // 540
    var doc_center_y = doc.height.as("px") / 2; // 540

    // Reveals layers
    var hosted_by_group = doc.layerSets.getByName("Hosted-By");
    hosted_by_group.visible = true;
    for(var i = 0; i < hosted_by_group.layers.length; i++){
        hosted_by_group.layers[i].visible = true;
    } // for
    
    // Change Name
    name_layer = hosted_by_group.layers.getByName("Name");
    name_layer.visible = true;
    name_layer.textItem.contents = pick.name;
    
    // Makes headshot visible
    var headshot_group = hosted_by_group.layerSets.getByName("Headshot");
    headshot_group.visible = true;
    
    // Changes host name
    var host_name_str = pick.lineup[0].replace(" ", "\r") // Lineup's only member
    var host_name_layer = hosted_by_group.layers.getByName("Comedian-Name");
    host_name_layer.textItem.contents = host_name_str
    
    // Places headshot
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
    headshot.translate(hosted_by_headshot_delta_x, hosted_by_headshot_delta_y);
} // hosted-by