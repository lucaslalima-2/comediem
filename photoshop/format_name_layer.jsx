/*
Saves PNG after session is updated
*/

// Global variables
function format_post_name(layer, text, x, y){
    layer.textItem.contents = text;
    layer.textItem.position = [x, y];
}; // function format_name