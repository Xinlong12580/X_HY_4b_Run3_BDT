mode=$1
year=$2
year_string="$year"__
if [[ $year == "2023" ]]; then
    year_string="$year"__menu1__
fi
echo $mode $year
eosdir="/XHY4bRun3_BDT_dataset"
echo $eospath$eosdir
QCD_files=$(eosls $eospath$eosdir | grep RegSig | grep "$year_string" | grep "All$mode" | grep MC_QCDJets)
echo $QCD_files
python hadd_BKGs.py datasets/QCD_RegSig_"$mode"_"$year".root $eosprefix$eospath$eosdir $QCD_files


Ms="MX-1600_MY-300 MX-1600_MY-500 MX-3000_MY-300 MX-3000_MY-500 MX-3000_MY-2000"
for M in $Ms; do
    Signal_files=$(eosls $eospath$eosdir | grep RegSig | grep "$year_string" | grep "All$mode" | grep $M) 
    echo $Signal_files
    python hadd_BKGs.py datasets/Signal_"$M"_RegSig_"$mode"_"$year".root $eosprefix$eospath$eosdir $Signal_files
done
