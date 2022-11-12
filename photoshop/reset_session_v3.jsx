/*
Reset photoshop session function
*/

// Recusive function to hide all layers + layer_sets under a given a top_layer
function hide_all_layers(top_layer){
    for(var i=0; i < top_layer.layerSets.length; i++){
        // Hide layer_set
        target_layer_set = top_layer.layerSets[i];
        target_layer_set.visible = false;
        // Recursively hide target_layer_set
        for(var j=0; j<target_layer_set.layerSets.length; j++){
            hide_all_layers(target_layer_set);
        } // for
        // Hide all layers at target_layer_set level
        for(var k=0; k<target_layer_set.layers.length; k++){
            target_layer_set.layers[k].visible = false;
        } // for
        // Hide all layers at top_layer level
        for(var l=0; l<top_layer.layers.length; l++){
            top_layer.layers[l].visible = false;
        } // for
        // Hides top_layer
        top_layer.visible = false;
    } // for
} // function hide_all_layers

// Recursive function to remove any placed headshots
function remove_headshots(top_layer){
    for(var i=0; i < top_layer.layerSets.length; i++){
        if(top_layer.layerSets[i].name=="Headshot"){
            var times = top_layer.layerSets[i].layers.length; // Necessary bc popping changes length of layers
            for(var j=0; j<times; j++){
                top_layer.layerSets[i].layers[0].remove(); // pops top headshot
            } // for
        }else{
            remove_headshots(top_layer.layerSets[i])
        } // if-else
    } // for
} // function

// Reset PS
function reset(doc, pick){
    // Find all groups
    var headliner_group = doc.layerSets.getByName("Headliner");
    var hosted_by_group = doc.layerSets.getByName("Hosted-By");
    var secret_lineup_group = doc.layerSets.getByName("Secret-Lineup");
    var roast_battle_group = doc.layerSets.getByName("Roast-Battle");
    var ensemble_group = doc.layerSets.getByName("Ensemble");
    var and_more_group = doc.layerSets.getByName("And-More");
    var lineup_group = ensemble_group.layerSets.getByName("Lineups-Premade");
    var month_day_group = doc.layerSets.getByName("Month-Day");
    var dow_group = doc.layerSets.getByName("Day-Of-The-Week");
    var favorite_show_group = doc.layerSets.getByName("Favorite-Show");
    var legend_group = doc.layerSets.getByName("Legend");
    var promo_group = legend_group.layerSets.getByName("Promo");
    var backgrounds_group = doc.layerSets.getByName("Backgrounds");

    // Hide all groups
    headliner_group.visible = false;
    hosted_by_group.visible = false;
    secret_lineup_group.visible = false;
    ensemble_group.visible = false;
    lineup_group.visible = false;
    month_day_group.visible = false;
    dow_group.visible = false;
    favorite_show_group.visible = false;
    legend_group.visible = false;
    promo_group.visible = false;
    backgrounds_group.visible = false;

    // Effective length
    var effective_lineup_length = 0;
    if(pick){
        if(pick.lineup.length > 6){ effective_lineup_length = 6;}
        else{effective_lineup_length = pick.lineup.length;}
    }

    // Hide all headliner layers
    // if(pick.headliner) {
    if(pick){
        if(pick.headliner){
            var headshot = headliner_group.layers.getByName(pick.lineup[0].toUpperCase());
            headshot.remove(); // deletes layer
        } // if
    } // if

    // Hides all hosted_by layers
    if(pick){
        if(pick.hosted_by){
            var headshot_group = hosted_by_group.layerSets.getByName("Headshot");
            for(var i = 0; i<hosted_by_group.layers.length; i++){
                hosted_by_group.layers[i].visible = false;
            } // for
            var headshot_group_length = headshot_group.layers.length;
            for(var i=0; i<headshot_group_length; i++){
                headshot_group.layers[0].remove();
            }
        } // if
    } // if 

    // Hide all secret lineup layers
    if(pick){
        if(pick.secret_lineup) {
            for (var i = 0; i < month_day_group.layers.length; i++) {
                month_day_group.layers[i].visible = false;
            } // for
        } // if
    } // if

    // Hide ensemble group layrs
    for(var i = 0; i<ensemble_group.layers.length; i++){
        ensemble_group.layers[i].visible = false;
    } // for

    // Hides and-more-group & and-more-group layers
    if(and_more_group.visible){
        and_more_group.visible = false;
        for(var i = 0; i<and_more_group.layers.length; i++){
            and_more_group.layers[i].visible = false;
        } // for
    } // if

    if(pick){
        if(pick.roast_battle){
            hide_all_layers(roast_battle_group);
            remove_headshots(roast_battle_group);
        } // if
    } // if pick
    // Need to revisit
    hide_all_layers(roast_battle_group);
    remove_headshots(roast_battle_group);

    // Hide lineups premade
    for(var i = 0; i<lineup_group.layers.length; i++){ // may not need
        lineup_group.layers[i].visible = false;
    } // for

    // Hide ensemble layers
    if(pick){
        if(effective_lineup_length > 1 && !pick.headliner){
            var length_group = lineup_group.layerSets.getByName("Length-"+effective_lineup_length.toString());
            for(var i = 1; i<length_group.layerSets.length+1; i++){ // Hides Comedien-* layers
                var comedian_group = length_group.layerSets.getByName("Comedian-"+i.toString());
                comedian_group.visible = false;
                for(var j = 0; j<comedian_group.length; j++){
                    comedian_group.layerSets[j].visible = false; // Hides Nametag, Headshot, Background              
                } // for
            } // for
        } // if
    } // if

    // Hides month_day layers
    for (var i = 0; i < month_day_group.layers.length; i++) {
        month_day_group.layers[i].visible = false;
    } // for

    // Hide dow layers
    for (var i = 0; i < dow_group.layers.length; i++) {
        dow_group.layers[i].visible = false;
    } // for

    // Hide favorite_show layers
    for (var i = 0; i < favorite_show_group.layers.length; i++) {
        favorite_show_group.layers[i].visible = false;
    } // for
    for (var i = 0; i < favorite_show_group.layerSets.length; i++) {
        favorite_show_group.layerSets[i].visible = false;
    } // for
    
     // Hide legend layers
    for (var i = 0; i < legend_group.layers.length; i++) {
        legend_group.layers[i].visible = false;
    } // for
    // Hide promo layers
    for (var i = 0; i < promo_group.layers.length; i++) {
        promo_group.layers[i].visible = false;
    } // for

    // Hide all premade lineups
    for(var i=2; i<lineup_group.layerSets.length+2; i++){
        var target_length_group = lineup_group.layerSets.getByName("Length-"+i.toString());
        target_length_group.visible = false;
        // Remove any existing headshots
        for(var j = 1; j<target_length_group.layerSets.length+1; j++){
            var target_comedian_group = target_length_group.layerSets.getByName("Comedian-"+j.toString());
            var target_headshot_group = target_comedian_group.layerSets.getByName("Headshot");
            var times = target_headshot_group.layers.length;
            for(var k = 0; k<times; k++){
                target_headshot_group.layers[0].remove();
            } // for
        } // for
    } // for

    // Hide backgrounds layers
    for (var i = 0; i < backgrounds_group.layers.length; i++) {
        backgrounds_group.layers[i].visible = false;
    } // for
} // function resetPS

