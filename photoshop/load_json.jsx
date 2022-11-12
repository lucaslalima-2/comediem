/*
Loads json file from memory.
*/

// Read-in Json function
function load_json(abs_path) {
    // var script = new File($.file_name);
    // var json_file = new File(script.path + "/" + relPath);
    var json_file = new File(abs_path);
    json_file.open("r");
    var str = json_file.read();
    json_file.close();
    return JSON.parse(str);
};// function loadJSON