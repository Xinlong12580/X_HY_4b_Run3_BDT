eosdir="XHY4bRun3_BDT_dataset"
files=$(eosls $eospath$eosdir)
> args.txt


mode=1p1
year="2022_2022EE_2023_2023BPix_2024_merged"
mxs='1600;1600;3000;3000;3000'
mys='300;500;300;500;2000'
years="${year//_/ }"
for f in $files; do    
    good_year=0
    for _year in $years; do
        if [[ $f == *$_year"__"* ]]; then
            good_year=1
        fi 
    done
    if [[ $f != *$mode* ||  $good_year == 0 ]]; then
        continue
    fi
    echo --mode $mode --year $year --mxs $mxs --mys $mys --fname $eosprefix$eospath$eosdir/$f >> args.txt
done

mode=2p1
year="2022_2022EE_2023_2023BPix_merged"
mxs='1600;1600;3000;3000;3000'
mys='300;500;300;500;2000'
years="${year//_/ }"
for f in $files; do    
    good_year=0
    for _year in $years; do
        if [[ $f == *$_year"__"* ]]; then
            good_year=1
        fi 
    done
    if [[ $f != *$mode* ||  $good_year == 0 ]]; then
        continue
    fi
    echo --mode $mode --year $year --mxs $mxs --mys $mys --fname $eosprefix$eospath$eosdir/$f >> args.txt
done

mode=2p1
year="2024"
mxs='1600;1600;3000;3000;3000'
mys='300;500;300;500;2000'
years="${year//_/ }"
for f in $files; do    
    good_year=0
    for _year in $years; do
        if [[ $f == *$_year"__"* ]]; then
            good_year=1
        fi 
    done
    if [[ $f != *$mode* ||  $good_year == 0 ]]; then
        continue
    fi
    echo --mode $mode --year $year --mxs $mxs --mys $mys --fname $eosprefix$eospath$eosdir/$f >> args.txt
done
