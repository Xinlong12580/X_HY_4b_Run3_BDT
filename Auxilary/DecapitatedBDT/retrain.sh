mode=$1
year=$2
MX=$3
MY=$4

Ms="1600_300 1600_500 3000_300 3000_500 3000_2000"
echo max_config_MX"$MX"_MY"$MY"_"$mode"_"$year".txt
while IFS= read -r line; do
    echo $line 
    IFS="_" read -r Method NTree MinNodeSize Shrinkage BaggedSampleFraction nCuts MaxDepth <<< "$line" 
    for M in $Ms; do
        IFS='_' read -ra parts <<< "$M"
        train_MX="${parts[0]}"
        train_MY="${parts[1]}"
        echo 'BDT_Trainer_discrete.C("'$mode'","'$year'","'$train_MX'","'$train_MY'",'"$NTree,$MinNodeSize,$Shrinkage,$BaggedSampleFraction,$nCuts,$MaxDepth, 70)"
        root -b -q 'BDT_Trainer_discrete.C("'$mode'","'$year'","'$train_MX'","'$train_MY'",'"$NTree,$MinNodeSize,$Shrinkage,$BaggedSampleFraction,$nCuts,$MaxDepth, 70)"
    done
    break
done < max_config_MX"$MX"_MY"$MY"_"$mode"_"$year".txt
