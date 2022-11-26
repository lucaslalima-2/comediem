/*
Reset photoshop session function
*/

// Recusive function to hide all layers + layer_sets under a given a top_layer
// and delete any headshots.
function hide_and_delete(top_layer){
    // For each group
    for(var i=0; i<top_layer.layerSets.length; i++){
        // Hide group
        target_layer_set = top_layer.layerSets[i];
        target_layer_set.visible = false;
        // Recursive to hide sub-groups
        hide_and_delete(target_layer_set);
    } // for
        
    // Hide all layers at top_layer level, end-case
    times = top_layer.layers.length;
    for(var j=0; j<times; j++){
        if(top_layer.name=="Headshot"){
            top_layer.layers[0].remove(); // pops top headshot
        } else {
            top_layer.layers[j].visible = false;
        }// if-else
    }// for

    // Hides top_layer
    top_layer.visible = false;
}// function

// Recusive function to hide all layers + layer_sets under a given a top_layer
// function hide_all_layers(top_layer){
//     for(var i=0; i < top_layer.layerSets.length; i++){
//         // Hide layer_set
//         target_layer_set = top_layer.layerSets[i];
//         target_layer_set.visible = false;

//         // Recursively hide target_layer_set
//         for(var j=0; j<target_layer_set.layerSets.length; j++){
//             hide_all_layers(target_layer_set);
//         } // for
        
//         // Hide all layers at target_layer_set level
//         for(var k=0; k<target_layer_set.layers.length; k++){
//             target_layer_set.layers[k].visible = false;
//         } // for
//     } // for
        
//     // Hide all layers at top_layer level
//     for(var l=0; l<top_layer.layers.length; l++){
//         top_layer.layers[l].visible = false;
//     } // for

//     // Hides top_layer
//     top_layer.visible = false;
// } // function hide_all_layers

// Recursive function to remove any placed headshots
// function remove_headshots(top_layer){
//     for(var i=0; i < top_layer.layerSets.length; i++){
//         if(top_layer.layerSets[i].name=="Headshot"){
//             var times = top_layer.layerSets[i].layers.length; // Necessary bc popping changes length of layers
//             for(var j=0; j<times; j++){
//                 top_layer.layerSets[i].layers[0].remove(); // pops top headshot
//             } // for
//         }else{
//             remove_headshots(top_layer.layerSets[i])
//         } // if-else
//     } // for
// } // function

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
        if(pick.headliner){
            // hide_all_layers(headliner_group);
            // remove_headshots(headliner_group);
            hide_and_delete(headliner_group);
        }// if

        // Clear hosted_by
        if(pick.hosted_by){
            // hide_all_layers(hosted_by_group);
            // remove_headshots(hosted_by_group);
            hide_and_delete(hosted_by_group);
        }// if

        // Clear secret_lineup
        if(pick.secret_lineup){
            // hide_all_layers(secret_lineup_group);
            hide_and_delete(secret_lineup_group);
        }// if

        // Clear roast_battle
        if(pick.roast_battle_group){
            // hide_all_layers(roast_battle_group);
            // remove_headshots(roast_battle_group);
            hide_and_delete(roast_battle_group);
        }// if

        // Clear ensemble
        if(ensemble_group.visible){
            // hide_all_layers(ensemble_group);
            // remove_headshots(ensemble_group);
            hide_and_delete(ensemble_group);
        }// if

        // Clear and_more
        if(pick.and_more || pick.lineup.length>6){
            // hide_all_layers(and_more_group);
            hide_and_delete(and_more_group);
        }// if
        
        if(pick.favoirte_show){
            // hide_all_layers(favorite_show_group);
            hide_and_delete(favorite_show_group);
        }// if

        // Clear misc.
        // hide_all_layers(month_day_group);
        // hide_all_layers(dow_group);
        // hide_all_layers(legend_group);
        // hide_all_layers(backgrounds_group)
        hide_and_delete(month_day_group);
        hide_and_delete(dow_group)
        hide_and_delete(legend_group);
        hide_and_delete(backgrounds_group);

    } else {
        // Headliner
        // hide_all_layers(headliner_group);
        // remove_headshots(headliner_group);
        hide_and_delete(headliner_group);
        
        // Hosted_by
        // hide_all_layers(hosted_by_group);
        // remove_headshots(hosted_by_group);
        hide_and_delete(hosted_by_group);
        
        // Secret_lineup
        // hide_all_layers(secret_lineup_group);
        hide_and_delete(secret_lineup_group);
        
        // Roast_battle
        // hide_all_layers(roast_battle_group);
        // remove_headshots(roast_battle_group);
        hide_and_delete(roast_battle_group);
        
        // Ensemble
        //hide_all_layers(ensemble_group);
        //remove_headshots(ensemble_group);
        hide_and_delete(ensemble_group);
        
        // And_more
        // hide_all_layers(and_more_group);
        hide_and_delete(and_more_group);
        
        // Misc
        // hide_all_layers(month_day_group);
        // hide_all_layers(dow_group);
        // hide_all_layers(favorite_show_group);
        // hide_all_layers(legend_group);
        // hide_all_layers(backgrounds_group)
        hide_and_delete(month_day_group);
        hide_and_delete(dow_group);
        hide_and_delete(favorite_show_group);
        hide_and_delete(legend_group);
        hide_and_delete(backgrounds_group);
    }
} // function resetPS