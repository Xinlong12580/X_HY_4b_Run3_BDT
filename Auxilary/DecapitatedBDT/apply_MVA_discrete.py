import ROOT
import os
from argparse import ArgumentParser
from pathlib import Path
parser=ArgumentParser()
parser.add_argument('--mode', type=str, dest='mode',action='store', required=True)
parser.add_argument('--year', type=str, dest='year',action='store', required=True)
parser.add_argument('--mxs', type=str, dest='mxs',action='store', required=True)
parser.add_argument('--mys', type=str, dest='mys',action='store', required=True)
parser.add_argument('--fname', type=str, dest='fname',action='store', default = "all")
args = parser.parse_args()

ROOT.gROOT.ProcessLine(".L MVA_evaluator.cc+")
MXs = [MX for MX in args.mxs.split(";")]
MYs = [MY for MY in args.mys.split(";")]
f=args.fname
print("Procesing: ", f)
rdf = ROOT.RDataFrame("Events", f)
for i in range(len(MXs)):
    MX = MXs[i]
    MY = MYs[i]
    if args.mode == "1p1":
        ROOT.gInterpreter.Declare(f'MVA_evaluator evaluator_MX{MX}_MY{MY}' + '(4, std::vector<std::string>({ "val1p1_Delta_Y", "MassHiggsCandidate_regressed_shift", "val1p1_Tagger_H_decapitated", "val1p1_Tagger_Y_decapitated"}), "BDTs/dataset_MX' + MX + "_MY" + MY + "_"  + args.mode + "_" + args.year +'_discrete/weights/TMVAClassification_BDTG_' + args.mode + "_" + args.year + '.weights.xml", 0, {} );')
    elif args.mode == "2p1":
        ROOT.gInterpreter.Declare(f'MVA_evaluator evaluator_MX{MX}_MY{MY}' +'(6, std::vector<std::string>({ "MassHiggsCandidate_regressed_shift", "val2p1_Tagger_H_decapitated", "val2p1_Tagger_b_Y0_decapitated", "val2p1_Tagger_b_Y1_decapitated", "val2p1_Delta_Y", "val2p1_cosThetaStar"}), "BDTs/dataset_MX' + MX + "_MY" + MY + "_" + args.mode + "_" + args.year  +'_discrete/weights/TMVAClassification_BDTG_' + args.mode + "_" + args.year  + '.weights.xml", 0, {} );')
    if args.mode == "1p1": 
        rdf = rdf.Define(f"BDTG_MX{MX}_MY{MY}", f"evaluator_MX{MX}_MY{MY}" + ".eval(std::vector<float>( {val1p1_Delta_Y, MassHiggsCandidate_regressed_shift, val1p1_Tagger_H_decapitated, val1p1_Tagger_Y_decapitated}))")
    elif args.mode == "2p1":
        rdf = rdf.Define(f"BDTG_MX{MX}_MY{MY}", f"evaluator_MX{MX}_MY{MY}" + ".eval(std::vector<float>({ MassHiggsCandidate_regressed_shift, val2p1_Tagger_H_decapitated, val2p1_Tagger_b_Y0_decapitated, val2p1_Tagger_b_Y1_decapitated, val2p1_Delta_Y, val2p1_cosThetaStar }))")

rdf.Snapshot("Events", f"BDT_" + Path(f).name)
