
/*
Json file configurations can be found in ../Daily Outputs/generate_test.json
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
https://www.youtube.com/watch?v=LxxqxEVYfVc&t=411s
*/

// Imported files
#include json2.js

// Read-in Json function
function loadJSON(relPath) {
    var script = new File($.fileName);
    var json_file = new File(script.path + "/" + relPath);

    json_file.open("r");
    var str = json_file.read();
    json_file.close();
    return JSON.parse(str);
} // function loadJSON

// Generates PNG for picked show
function generatePick(pick) {
    var doc = app.activeDocument; // Store open document

    // Update Day Of Week
    var header_group = doc.layerSets.getByName("Header");
    var dow_layer = header_group.layers.getByName("Day-Of-Week");
    dow_layer.textItem.contents = pick.day_of_week;

    // Update Month-Day
    var month_day_group =  header_group.layerSets.getByName("Month-Day-DOW");
    var month_day_layer = month_day_group.layers.getByName(pick.day_of_week); // for correct positioning
    // Hides monthDay layers first
    for (var i = 0; i < month_day_group.layers.length; i++) {
        month_day_group.layers[i].visible = false;
    } 
    month_day_layer.visible = true;
    month_day_layer.textItem.contents = pick.month_day;

    // Update Title
    var body_group = doc.layerSets.getByName("Body");
    var title_layer = body_group.layers.getByName("Title");
    title_layer.textItem.contents = pick.name;

    // Update Lineup
    // Max line length is 20 characters
    var lineup_str = "";
    var current_line = "";
    var number_of_lines = 0;
    var max_line_length = 30; // Trial-and-error value
    var spacer = " " + String.fromCharCode(0xB7) + " "; // Dot character
    var lineup_layer = body_group.layers.getByName("Lineup");
    for (var i = 0; i<pick.lineup.length; i++) {
        comedian = pick.lineup[i];
        if(current_line.length + comedian.length + spacer.length < max_line_length){
            if (current_line == ""){
                current_line += comedian; // new line, simply append
            } else {
                current_line += spacer + comedian; // if less than max_line_length, append
            } // if else
        } else {
            // greater than max_line_length
            // need to add curerntLine then append "\r" stroke
            // reset current_line
            // append comedian name
            lineup_str += current_line + "\r";
            number_of_lines += 1;

            // Break for too many comedians
            if (number_of_lines == 5){
                break;
            }// if

            current_line = comedian;
            // end-case
            if (i==pick.lineup.length-1){
                lineup_str += current_line;
            }
        } // if else
    } // for
    lineup_layer.textItem.contents = lineup_str;

    // Update "+ More" Layer if too many comedians
    var more_layer = body_group.layers.getByName("More");
    if (number_of_lines == 5){
        more_layer.visible = true;
    } else{
        more_layer.visible = false;
    } // if else

    // Update Venue-Time-Price
    // Note: venue char max length is ~20 chars
    var vtp_str = pick.venue + "   " + pick.time + "   $" + pick.price;
    var vtp_layer = body_group.layers.getByName("Venue-Time-Price");
    vtp_layer.textItem.contents = vtp_str;

    // Update Favorite Show
    var legend_group = doc.layerSets.getByName("Legend");
    var award_group = legend_group.layerSets.getByName("Award");
    if (pick.favorite_show){
        award_group.visible = true;
    } else {
        award_group.visible = false;
    } // if-else

    // Update Roast Battle
    var roast_battle_group = legend_group.layerSets.getByName("Roast-Battle");
    if (pick.roast_battle){
        roast_battle_group.visible = true;
    } else {
        roast_battle_group.visible = false;
    } // if-else

    // Update Two Drink Minimum
    var tow_drink_minimum_group = legend_group.layerSets.getByName("Two-Drink-Minimum");
    if (pick.two_drink_minimum) {
        tow_drink_minimum_group.visible = true;
    } else {
        tow_drink_minimum_group.visible = false;
    } // if-else

    // Update Background
    var background_group = doc.layerSets.getByName("Background-Colors");
    var background_layer = background_group.layers.getByName(pick.day_of_week);
    // Hides background layers first
    for (var i = 0; i < background_group.layers.length; i++) {
        background_group.layers[i].visible = false;
    } 
    background_layer.visible = true;
} // function processPick

// Saving function
function savePNG(date, serial){
    var doc = app.activeDocument;
    // Relative to open PS session
    var file = new File(doc.path + "/../Posted/" + date + "_" + serial.toString() + ".png");
    var save_opts = new PNGSaveOptions();
    doc.saveAs(file, save_opts, true);
} // function savePNG

// Main function to generate PNGs
(function main() {
    // Load Daily Picks JSON generated by Main.py
    // Relative to executable file
    var daily_picks = loadJSON("../Daily\ Outputs/Json/generate_test.json");

    // Generates PS PNGs
    for (var i = 0; i < daily_picks.length; i++){
        var pick = daily_picks[i];
        generatePick(pick);

        // Build Date for Filename
        var date_data = pick.date.split("-");
        var filename_date = "";
        for(var j = 0; j < date_data.length; j++) {
            filename_date += date_data[j];
        } // for

        // Save PNG
        savePNG(filename_date, i);
    } //for
})(); // Main function