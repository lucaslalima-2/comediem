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
#include reset_session.jsx;
#include save_png.jsx;
#include place_file.jsx;
#include make_roast_battle_post.jsx;
#include make_headliner_post.jsx;
#include make_secret_lineup_post.jsx;
#include make_hosted_by_post.jsx;
#include make_ensemble_post.jsx;
#include build_venue_string.jsx;

// Global variables
var picks_dir_path = "~/Desktop/Comediem/daily_outputs/json/picks/"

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
    9:"J",
    10:"K",
    11:"L",
    12:"M",
    13:"N",
    14:"0",
    15:"P",
    16:"Q",
    17:"R",
    18:"S",
    19:"T",
    20:"U",
    21:"V",
    22:"W",
    23:"X",
    24:"Y",
    25:"Z",
    26:"AA",
    27:"AB",
    28:"AC",
    29:"AD",
    30:"AE",
    31:"AF",
    32:"AG",
    33:"AH",
    34:"AI"
};

// Generates PNG for picked show
function generate_post(doc, pick, pick_num) {
    // Find all groups
    var month_day_group = doc.layerSets.getByName("Month-Day");
    var dow_group = doc.layerSets.getByName("Day-Of-The-Week");
    var favorite_show_group = doc.layerSets.getByName("Favorite-Show");
    var legend_group = doc.layerSets.getByName("Legend");
    var promo_group = legend_group.layerSets.getByName("Promo");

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
    if(pick.favorite_show){
        for(var i = 0; i < favorite_show_group.layers.length; i++){
            favorite_show_group.layers[i].visible = true;
        }// for
        for(var i = 0; i < favorite_show_group.layerSets.length; i++){
            favorite_show_group.layerSets[i].visible = true;
            for(var j=0;j<favorite_show_group.layerSets[i].layers.length;j++){
                favorite_show_group.layerSets[i].layers[j].visible=true;
            }// for
        }// for
        favorite_show_group.visible = true;
    }// if

    // Legend
    legend_group.visible = true;

    // Venue
    var venue_layer = legend_group.layers.getByName("Venue"); // limit 20 char
    var final_venue_str = build_venue_str(pick);
    venue_layer.textItem.contents = final_venue_str;
    venue_layer.visible = true;

    // Time-Price 
    var time_price_layer = legend_group.layers.getByName("Time-Price");
    var price_str = null;
    if(isNaN(parseInt(pick.price))){ // if pick.price is text like "Donation", etc.
        price_str = pick.price;
    }else if(pick.price=="0"){
        price_str = "FREE";
    }else{
        price_str = "$" + pick.price;
    }// if-else
    time_price_layer.textItem.contents = pick.time + "   " + price_str;
    time_price_layer.visible = true;

    // Comment Section
    comment_layer = legend_group.layers.getByName("Comment");
    comment_str = "";
    // Comment field
    if(pick.comment && pick.comment.toUpperCase()!="NONE"){
        if(comment_str){comment_str += ", "}
        comment_str += pick.comment;
    }// if
    
    // Two_drink_min
    if(pick.two_drink_min){
        if(comment_str){comment_str += ", "}
        comment_str += "Two Drink Min.";
    }// if
    comment_layer.textItem.contents = comment_str
    comment_layer.visible = true;
    
    // Logo
    logo_layer = legend_group.layers.getByName("Logo");
    // logo_layer = legend_group.layers.getByName("Logo_Thanksgiving"); // Holiday Logo
    // logo_layer = legend_group.layers.getByName("Logo_Christmas"); // Holiday Logo
    logo_layer.visible = true;
    
    // Promo
    for(var i = 0; i < promo_group.layers.length; i++){
        promo_group.layers[i].visible = true;
    }// for
    promo_code_layer = promo_group.layers.getByName("Promo-Code");
    if(pick.promo && pick.promo.toUpperCase() != "NONE"){
        promo_code_layer.textItem.contents = pick.promo;
    } else {
        promo_code_layer.visible = false;
    }// if-else
    promo_group.visible = true;

    // Backgrounds
    var background_group = doc.layerSets.getByName("Backgrounds");
    background_group.visible = true;
    // target_background_group = background_group.layerSets.getByName(pick.day_of_week); // override for final post
    target_background_group = background_group.layerSets.getByName("Black")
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

    // Alert user of how many slides will be genereated
    alert("You've picked "+daily_picks.length.toString()+" shows.");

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
        if(input_date.toLowerCase() == "test"){
            return;
        } else{
            reset(doc, pick);
        }// if
    }// for
})();// Main function