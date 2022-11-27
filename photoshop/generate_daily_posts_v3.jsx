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
#include make_headliner_post.jsx;
#include make_secret_lineup_post.jsx;
#include make_hosted_by_post.jsx;
#include make_ensemble_post.jsx;

// Global variables
// var headshots_dir_path = "~/Desktop/Comediem/library/graphics/posts/comedian_headshots/"; // path to headshots
var picks_dir_path = "~/Desktop/Comediem/daily_outputs/json/picks/"
// var x_center_pt = 367; // could be wrong
// var y_center_pt = 336; // could be wrong
// var headliner_headshot_y = 419; // 30 px below "Headliner Show"
// var headliner_name_y = 287; // 30 px above healinder body
// var headliner_body_y = 388; // 30 px below headliner name
// var headliner_scale_factor = 40;
// var showname_map_lb = 13; // lb of showname_map
// var showname_map_ub = 18; // ub of showname_map
// var secret_show_one_line_y = 473; // 30 px from "Secret Lineup"
// var secret_show_two_line_y = 348; // 30 px from "Secret Lineup"
// var secret_show_max_char = 13; // secret show max characters in line
// var nameplate_map_lb = 10;
// var nameplate_map_ub = 18;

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
// var showname_map = {
//     13:30,
//     14:29,
//     15:28,
//     16:27,
//     17:26,
//     18:25,
//     19:23,
//     20:23
// };

// Title positions
// var ensemble_one_line_title_loc_map = {
//     2:[x_center_px, 318], // Two comedians, 90 px from foreground box
//     3:[x_center_px, 305], // Three comedians
//     4:[x_center_px, 250], // Four comedians, 81 px from foreground box // Done
//     5:[x_center_px, 250], // Five comedian ensemble 81 px from foreground box // Done
//     6:[x_center_px, 250] // Six comedian ensemble 81 px from foreground box // Done
// }

// var ensemble_two_line_title_loc_map = {
//     2:[x_center_px, 254], // Two comedians, 60 px from foreground box
//     3:[x_center_px, 235], // Three comedians ensemble 80 px from foreground box // Done
//     4:[x_center_px, 187], // Four comedians // Done
//     5:[x_center_px, 187], // Five comedian ensemble 40 px from foreground box // Done
//     6:[x_center_px, 187] // Six comedian ensemble 40 px from foreground box // Done
// }

// Scale factors for comedian headshots in ensembles
// var ensemble_scale_factor= {
//     2:37, // Two comedian ensemble
//     3:30, // Three comedian
//     4:25, // Four comedian
//     5:25, // Five comedian
//     6:25 // Six comedian
// }

// Headshot background colors based on dow
// var headshot_background_color = {
//     "Monday":"be3538",
//     "Tuesday":"7f66a1",
//     "Wednesday":"d66fce",
//     "Thursday":"4253bc",
//     "Friday":"388f52",
//     "Saturday":"e25f32",
//     "Sunday":"f2c84f"
// }

// Position dict used for placing ensemble comedians from center of canvas
// var position_deltas = {
//     2:[[250, -40], [-250, -40]], // two comedians
//     3:[[350, 10], [0, 10], [-350, 10]], // three comedians
//     4:[[172,102], [-172,102], [170,-177], [-170,-177]], // four comedians // Done
//     5:[[340,102], [0,102], [-340,102], [172,-177], [-172,-177]], // five comedians // Done
//     6:[[340,102], [0,102], [-340,102], [340,-177], [0,-177], [-340,-177]] // six comedians // Done
// };

// Used to format nameplate font size // BE CAREFUL
// var nameplate_map = {
//     2:{10:15, 11:14, 12:13, 13:12, 14:11, 15:10, 16:10, 17:10, 18:10},
//     3:{10:10, 11:10, 12:9.5, 13:9.5, 14:9, 15:8, 16:8, 17:7.5, 18:7},
//     4:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5},
//     5:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5},
//     6:{10:10, 11:9, 12:8, 13:7.5, 14:7.25, 15:7, 16:6.5, 17:6, 18:5.5}
// }

// // Finds nameplace location
// function find_nameplate_coords(ensemble_length, index, name_length, two_line) {
//     // Converts num_of_comedians to location
//     // Based off font size 10
//     var nameplate_loc_map = {
//         2:[[302,790],[780,790]],
//         3:[[190,692],[540,692],[889,692]],
//         4:[[370,570],[710,570],[370,858],[710,858]],
//         5:[[200,570],[540,570],[880,570],[370,858],[710,858]],
//         6:[[200,570],[540,570],[880,570],[199.5,856],[540,856],[880,856]]
//     }

//     var text_length_lb = 10;
//     var text_length_ub = 18;
//     // Lenght to delta map
//     var nameplate_y_delta = { // text placement comes from origin 0,0 (increasing value moves text south)
//         2:{10:5, 11:4, 12:1, 13:0, 14:-0.5, 15:-2, 16:-2, 17:-2, 18:-2},
//         3:{10:-4, 11:-5, 12:-5, 13:-4, 14:-7, 15:-7.5, 16:-6, 17:-7.5, 18:-7.5},
//         4:{10:-4, 11:-5, 12:-6.5, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5}, // Done
//         5:{10:-4, 11:-5, 12:-7, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5}, // Done
//         6:{10:-4, 11:-5, 12:-6.5, 13:-7, 14:-8, 15:-7.5, 16:-9, 17:-9, 18:-7.5} // Done
//     }
    
//     var coords = nameplate_loc_map[ensemble_length][index];
//     var x = coords[0];
//     var two_line_delta = 22;
//     if(!two_line){
//         var effective_name_length = 0;
//         if(name_length < text_length_lb) {effective_name_length = text_length_lb;}
//         else if (name_length > text_length_ub) {effective_name_length = text_length_ub;}
//         else{effective_name_length = name_length;}
//         var y = coords[1] + nameplate_y_delta[ensemble_length][effective_name_length];
//     } else {
//         var y = coords[1] - two_line_delta; // adjusts y-coord
//     } // if else

//     return [x, y]
// };// function 

// Generates PNG for picked show
function generate_post(doc, pick, pick_num) {
    // Document variables
    // var doc_center_x = doc.width.as("px") / 2; // 540
    // var doc_center_y = doc.height.as("px") / 2; // 540

    // Find all groups
    var headliner_group = doc.layerSets.getByName("Headliner");
    var hosted_by_group = doc.layerSets.getByName("Hosted-By");
    var secret_lineup_group = doc.layerSets.getByName("Secret-Lineup");
    var ensemble_group = doc.layerSets.getByName("Ensemble");
    // var and_more_group = doc.layerSets.getByName("And-More");
    var month_day_group = doc.layerSets.getByName("Month-Day");
    var dow_group = doc.layerSets.getByName("Day-Of-The-Week");
    var favorite_show_group = doc.layerSets.getByName("Favorite-Show");
    var legend_group = doc.layerSets.getByName("Legend");
    var promo_group = legend_group.layerSets.getByName("Promo");
    var backgrounds_group = doc.layerSets.getByName("Backgrounds");

    // Hide all groups
    // headliner_group.visible = false;
    // hosted_by_group.visible = false;
    // secret_lineup_group.visible = false;
    // ensemble_group.visible = false;
    // month_day_group.visible = false;
    // dow_group.visible = false;
    // favorite_show_group.visible = false;
    // legend_group.visible = false;
    // promo_group.visible = false;
    // backgrounds_group.visible = false;

    // Headliner
    if(pick.headliner || pick.album_recording){
        generate_headliner_post(doc, pick);
    }// if 

    // Secret_lineup
    if(pick.secret_lineup){
        generate_secret_lineup_post(doc, pick);
    }// if

    // Hosted_by
    if(pick.hosted_by){
        generate_hosted_by_post(doc, pick);
    }// if

    // Ensemble
    if(pick.lineup.length > 1 && !pick.headliner &&! pick.roast_battle && !pick.album_recording && !pick.secret_lineup && !pick.hosted_by){
        generate_ensemble_post(doc, pick);
    }// if 

    // Roast Battle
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
            for(var j=0;j<favorite_show_group.layerSets[i].layers.length;j++){
                favorite_show_group.layerSets[i].layers[j].visible=true;
            }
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

    // Comment Section
    comment_layer = legend_group.layers.getByName("Comment");
    comment_str = "";

    // Comment field
    if(pick.comment && pick.comment.toUpperCase()!="NONE"){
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
    if(pick.promo && pick.promo.toUpperCase() != "NONE"){
        promo_code_layer.textItem.contents = pick.promo;
    } else {
        // promo_code_layer.textItem.content = "";
        promo_code_layer.visible = false;
    } // if
    promo_group.visible = true;

    // Backgrounds
    var background_group = doc.layerSets.getByName("Backgrounds");
    background_group.visible = true;
    // var background_layer = background_group.layers.getByName(pick.day_of_week);
    // background_layer.visible = true;
    target_background_group = background_group.layerSets.getByName(pick.day_of_week);
    target_background_group.visible=true;
    for(var i=0;i<target_background_group.layers.length;i++){
        target_background_group.layers[i].visible = true;
    } // for

    // Build Date for Filename
    var date_data = pick.date.split("-");
    var filename_date = "";
    for(var j = 0; j < date_data.length; j++) {
        filename_date += date_data[j];
    } // for

    // Save PNG
    save(doc, filename_date, num_to_alpha[pick_num]);

}; // function generatePick

// Main function to generate PNGs
(function main() {
    // Load Daily Picks JSON generated by Main.py
    var input_date = prompt("Target date json:", "<date>");
    var target_path = picks_dir_path+input_date+".json";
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
        // reset(doc, pick);
    }
})(); // Main function