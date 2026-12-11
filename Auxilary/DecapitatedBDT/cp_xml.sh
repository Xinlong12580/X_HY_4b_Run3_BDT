modes=(1p1 2p1)
years=(2022_2022EE_2023_2023BPix_2024_merged 2022_2022EE_2023_2023BPix_merged 2024)
for mode in ${modes[@]}; do
    for year in ${years[@]}; do
        echo $mode $year
        cp BDTs/dataset_MX1600_MY300_"$mode"_"$year"_discrete/weights/TMVAClassification_BDTG_"$mode"_"$year".weights.xml ../../raw_nano/BDTs
        cp BDTs/dataset_MX1600_MY500_"$mode"_"$year"_discrete/weights/TMVAClassification_BDTG_"$mode"_"$year".weights.xml ../../raw_nano/BDTs
    done
done
