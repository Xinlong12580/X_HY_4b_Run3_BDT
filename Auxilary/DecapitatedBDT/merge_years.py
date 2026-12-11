import ROOT
import os
from argparse import ArgumentParser
import re
parser=ArgumentParser()
parser.add_argument('--mode', type=str, dest='mode',action='store', required=True)
parser.add_argument('--years', type=str, dest='years',action='store', required=True)
args = parser.parse_args()
years = args.years.split(";")
base_files = [ "datasets/" + f for f in os.listdir("datasets/") if ( f.startswith("QCD") or f.startswith("Signal")) and "merged" not in f and years[0] + ".root" in f and args.mode in f ]
for base_file in base_files:
    files = []
    for year in years:
        f = base_file.replace(years[0], year)
        print(f)
        if (not os.path.exists(f)) or ROOT.RDataFrame("Events",f).Count().GetValue() < 2:
            continue
        files.append(f)
    if len(files) < len(years):
        continue
    rdf = ROOT.RDataFrame("Events",files)
    print("hadding files: ")
    print(files)
    out_year = args.years.replace(";", "_")
    out_year += "_merged"
    print(out_year)

    branch_sets = []

    for input_file in files:
        root_file = ROOT.TFile.Open(input_file, "READ")
        tree = root_file.Get("Events")

        branch_sets.append({
            branch.GetName()
            for branch in tree.GetListOfBranches()
        })

        root_file.Close()

    common_columns = set.intersection(*branch_sets)

    wanted_pattern = re.compile(
        r"BDT_weight|val.*|Tagger_.*|sample_ID|year_ID|"
        r"MassHiggsCandidate.*|MX|MY|idx.*|Mass.*|event_Idx|cosThetaStar|deltaEta"
    )

    columns = sorted(
        column
        for column in common_columns
        if wanted_pattern.search(column)
    )
    rdf = rdf.Filter("flag_training")
    rdf.Snapshot("Events", base_file.replace(years[0], out_year), columns)
