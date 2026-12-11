#!/usr/bin/env bash
set -euo pipefail

for year in 2022 2022EE 2023 2023BPix 2024; do
    for mode in 1p1 2p1; do
        #./prepare_dataset.sh $mode $year
        :
    done
done

#python merge_years.py --mode 1p1 --years "2022;2022EE;2023;2023BPix;2024"
#python merge_years.py --mode 2p1 --years "2022;2022EE;2023;2023BPix"
mode=1p1
MX=1600
MY=300
#./optimize_hypeparameters.sh $mode 2022_2022EE_2023_2023BPix_2024_merged $MX $MY 
#python compare_AUCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY
#python plot_ROCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY
#./retrain.sh $mode 2022_2022EE_2023_2023BPix_2024_merged $MX $MY
#python plot_BDTG.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY
#python plot_BDT_inputs.py BDTs/TMVAC_MX"$MX"_MY"$MY"_"$mode"_2022_2022EE_2023_2023BPix_2024_merged_discrete.root 1p1 -o BDT_plots
python compare_AUCs_test_and_train.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY

mode=2p1
MX=1600
MY=500
#./optimize_hypeparameters.sh $mode 2022_2022EE_2023_2023BPix_merged $MX $MY 
#python compare_AUCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_merged --mx $MX --my $MY
#python plot_ROCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_merged --mx $MX --my $MY
#./retrain.sh $mode 2022_2022EE_2023_2023BPix_merged $MX $MY
#python plot_BDTG.py --mode $mode --year 2022_2022EE_2023_2023BPix_merged --mx $MX --my $MY
#python plot_BDT_inputs.py BDTs/TMVAC_MX"$MX"_MY"$MY"_"$mode"_2022_2022EE_2023_2023BPix_merged_discrete.root 2p1_1 -o BDT_plots
python compare_AUCs_test_and_train.py --mode $mode --year 2022_2022EE_2023_2023BPix_merged --mx $MX --my $MY

mode=2p1
MX=1600
MY=500
#./optimize_hypeparameters.sh $mode 2024 $MX $MY 
#python compare_AUCs_paraTuning.py --mode $mode --year 2024 --mx $MX --my $MY
#python plot_ROCs_paraTuning.py --mode $mode --year 2024 --mx $MX --my $MY
#./retrain.sh $mode 2024 $MX $MY
#python plot_BDTG.py --mode $mode --year 2024 --mx $MX --my $MY
#python plot_BDT_inputs.py BDTs/TMVAC_MX"$MX"_MY"$MY"_"$mode"_2024_discrete.root 2p1_2 -o BDT_plots
python compare_AUCs_test_and_train.py --mode $mode --year 2024 --mx $MX --my $MY


