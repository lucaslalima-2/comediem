/*
Saves PNG after session is updated
*/

// Global variables
OUTPUT_PATH = "/Users/luke/Desktop/Comediem/library/graphics/posts/posted/"

function save(doc, date, serial){
    // var doc = app.activeDocument;
    // Relative to open PS session
    // var file = new File(doc.path + "/../Posted/" + date + "_" + serial + ".png");
    var file = new File(OUTPUT_PATH + date + "_" + serial + ".png");
    var save_opts = new PNGSaveOptions();
    doc.saveAs(file, save_opts, true);
}; // function savePNG