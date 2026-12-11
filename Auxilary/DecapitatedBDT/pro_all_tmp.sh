#!/usr/bin/env bash
set -euo pipefail

for year in 2022 2022EE 2023 2023BPix 2024; do
#for year in 2023; do
    for mode in 1p1 2p1; do
        #./prepare_dataset.sh $mode $year
        :
    done
done

#python merge_years.py --mode 1p1 --years "2022;2022EE;2023;2023BPix;2024"
#python merge_years.py --mode 2p1 --years "2022;2022EE;2023;2023BPix"
#python merge_years.py --mode 2p1 --years "2024"

mode=1p1
MX=1600
MY=300
#./optimize_hypeparameters.sh $mode 2022_2022EE_2023_2023BPix_2024_merged $MX $MY 
#python compare_AUCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY
#python plot_ROCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY
#./retrain.sh $mode 2022_2022EE_2023_2023BPix_2024_merged $MX $MY


mode=2p1
MX=1600
MY=500
./optimize_hypeparameters.sh $mode 2022_2022EE_2023_2023BPix_merged $MX $MY 
python compare_AUCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_merged --mx $MX --my $MY
python plot_ROCs_paraTuning.py --mode $mode --year 2022_2022EE_2023_2023BPix_merged --mx $MX --my $MY


mode=2p1
MX=1600
MY=500
./optimize_hypeparameters.sh $mode 2024 $MX $MY 
python compare_AUCs_paraTuning.py --mode $mode --year 2024 --mx $MX --my $MY
python plot_ROCs_paraTuning.py --mode $mode --year 2024 --mx $MX --my $MY


exit
./retrain.sh $mode 2022_2022EE_2023_2023BPix_2024_merged $MX $MY

python plot_BDTG.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY

python apply_MVA_discrete.py --mode $mode --year 2022_2022EE_2023_2023BPix_2024_merged --mx $MX --my $MY

python make_BKG_template.py --mode $mode --year 2024
