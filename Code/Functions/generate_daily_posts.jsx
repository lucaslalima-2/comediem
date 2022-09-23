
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
#include json2.js;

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
}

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

    // Title
    var body_group = doc.layerSets.getByName("Body");
    var title_group = body_group.layerSets.getByName("Title");
    var ensemble_group = title_group.layerSets.getByName("Ensemble")
    var headliner_group = title_group.layerSets.getByName("Headliner")

    // Hide Ensemble  & Headliner Groups
    for (var i = 0; i < ensemble_group.layers.length; i++) {
        ensemble_group.layers[i].visible = false;
    }
    ensemble_group.visible = false;
    for (var i = 0; i < headliner_group.layers.length; i++){
        headliner_group.layers[i].visible = false;
    }
    headliner_group.visible = false;

    if(pick.headliner==false && pick.album_recording==false){
        // If ensemble show, update title
        var big_font_char_limit = 14;
        if(pick.name.length <= big_font_char_limit){
            var title_layer = ensemble_group.layers.getByName("Limit-14-Size-26");
            title_layer.visible = true;
            title_layer.textItem.contents = pick.name;
        } else {
            var title_layer = ensemble_group.layers.getByName("Limit-30-Size-16");
            title_layer.visible = true;
            var title_str = "";
            // Builds multiple line title
            for(var i = 0; i < pick.name.split(" ").length; i++){
                if (title_str.length + pick.name.split(" ")[i].length + 1 <= 15){
                    title_str += pick.name.split(" ")[i] + " ";
                } else {
                    title_str += "\r" + pick.name.split(" ")[i];
                }//if else
            } // for
            title_layer.textItem.contents = title_str;
        } // if else
        ensemble_group.visible = true;
    } else if(pick.album_recording){
        // If album recording show
        var headliner_body = headliner_group.layers.getByName("Body");
        headliner_body.textItem.contents = "Album Recording"
        headliner_body.visible = true;
        var headliner_title = headliner_group.layers.getByName("Title");
        headliner_title.textItem.contents = pick.lineup[0];
        headliner_title.visible = true;
        headliner_group.visible = true;
    } else {
        // If headliner show
        var headliner_body = headliner_group.layers.getByName("Body");
        headliner_body.textItem.contents = "Headliner Event"
        headliner_body.visible = true;
        var headliner_title = headliner_group.layers.getByName("Title");
        headliner_title.textItem.contents = pick.lineup[0];
        headliner_title.visible = true;
        headliner_group.visible = true;
    } // if-elif-else

    // Update Lineup
    // Max line length is 20 characters
    var lineup_str = "";
    var current_line = "";
    var number_of_lines = 0;
    var max_line_length = 30; // Trial-and-error value
    var spacer = " " + String.fromCharCode(0xB7) + " "; // Dot character
    var lineup_layer = ensemble_group.layers.getByName("Lineup");
    lineup_layer.visible = false;
    if (pick.lineup.length <= 5){
        // Less than 5 comedians in ensemble
        for(var i = 0; i < pick.lineup.length; i++){
            lineup_str += pick.lineup[i] + "\r";
        } // for
    } else {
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
                // need to add curernt_line then append "\r" stroke
                // reset current_line
                // append comedian name
                lineup_str += current_line + "\r";
                number_of_lines += 1;

                // Break for too many comedians
                if (number_of_lines == 5){
                    break;
                }// if

                current_line = comedian;
            } // if else
            if (i==pick.lineup.length-1){ // end-case
                lineup_str += current_line;
            } //if
        } // for
    } // if else
    lineup_layer.textItem.contents = lineup_str;
    lineup_layer.visible = true;

    // Update "+ More" Layer if too many comedians
    var more_layer = ensemble_group.layers.getByName("More");
    if (number_of_lines == 5){
        more_layer.visible = true;
    } else{
        more_layer.visible = false;
    } // if else

    // Update Venue-Time-Price
    // Note: venue char max length is ~20 chars
    if (pick.price == "0"){
        var p_str = "Free"
    } else {
        var p_str = "$" + pick.price
    }
    var vtp_str = pick.venue + "   " + pick.time + "   " + p_str;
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
    var two_drink_minimum_group = legend_group.layerSets.getByName("Two-Drink-Minimum");
    if (pick.two_drink_min) {
        two_drink_minimum_group.visible = true;
    } else {
        two_drink_minimum_group.visible = false;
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
    var file = new File(doc.path + "/../Posted/" + date + "_" + serial + ".png");
    var save_opts = new PNGSaveOptions();
    doc.saveAs(file, save_opts, true);
} // function savePNG

// Main function to generate PNGs
(function main() {
    // Load Daily Picks JSON generated by Main.py
    // Relative to executable file
    var daily_picks = loadJSON("../Daily\ Outputs/Json/Picks/09-23-2022.json");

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
        savePNG(filename_date, num_to_alpha[i]);
    } //for
})(); // Main function