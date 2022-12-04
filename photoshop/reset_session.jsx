/*
Reset photoshop session function
*/

// Recusive function to hide all layers + layer_sets under a given a top_group
// and delete any headshots.
function hide_and_delete(top_group){
    // For each group
    for(var i=0; i<top_group.layerSets.length; i++){
        // Hide group
        target_layer_set = top_group.layerSets[i];
        target_layer_set.visible = false;
        // Recursive to hide sub-groups
        hide_and_delete(target_layer_set);
    } // for
        
    // Hide all layers at top_group level, end-case
    times = top_group.layers.length;
    for(var j=0; j<times; j++){
        if(top_group.name=="Headshot"){
            top_group.layers[0].remove(); // pops top headshot
        } else {
            top_group.layers[j].visible = false;
        }// if-else
    }// for

    // Hides top_group
    top_group.visible = false;
}// function

// Reset PS
function reset(doc, pick){
    // Find all groups
    var headliner_group = doc.layerSets.getByName("Headliner");
    var hosted_by_group = doc.layerSets.getByName("Hosted-By");
    var secret_lineup_group = doc.layerSets.getByName("Secret-Lineup");
    var roast_battle_group = doc.layerSets.getByName("Roast-Battle");
    var ensemble_group = doc.layerSets.getByName("Ensemble");
    var and_more_group = doc.layerSets.getByName("And-More");
    var month_day_group = doc.layerSets.getByName("Month-Day");
    var dow_group = doc.layerSets.getByName("Day-Of-The-Week");
    var favorite_show_group = doc.layerSets.getByName("Favorite-Show");
    var legend_group = doc.layerSets.getByName("Legend");
    var backgrounds_group = doc.layerSets.getByName("Backgrounds");
    
    if(pick){
        // Clear headliner
        if(pick.headliner || pick.album_recording){
            hide_and_delete(headliner_group);
        }// if

        // Clear hosted_by
        if(pick.hosted_by){
            hide_and_delete(hosted_by_group);
        }// if

        // Clear secret_lineup
        if(pick.secret_lineup){
            hide_and_delete(secret_lineup_group);
        }// if

        // Clear roast_battle
        if(pick.roast_battle_group){
            hide_and_delete(roast_battle_group);
        }// if

        // Clear ensemble
        if(ensemble_group.visible){
            hide_and_delete(ensemble_group);
        }// if

        // Clear and_more
        if(pick.and_more || pick.lineup.length>6){
            hide_and_delete(and_more_group);
        }// if
        
        // Clear misc.
        hide_and_delete(month_day_group);
        hide_and_delete(dow_group)
        hide_and_delete(favorite_show_group); // feels redundant
        hide_and_delete(legend_group);
        hide_and_delete(backgrounds_group);

    } else {
        // Headliner
        hide_and_delete(headliner_group);
        
        // Hosted_by
        hide_and_delete(hosted_by_group);
        
        // Secret_lineup
        hide_and_delete(secret_lineup_group);
        
        // Roast_battle
        hide_and_delete(roast_battle_group);
        
        // Ensemble
        hide_and_delete(ensemble_group);
        
        // And_more
        hide_and_delete(and_more_group);
        
        // Misc
        hide_and_delete(month_day_group);
        hide_and_delete(dow_group);
        hide_and_delete(favorite_show_group);
        hide_and_delete(legend_group);
        hide_and_delete(backgrounds_group);
    }
} // function resetPS