import ROOT
import os
import sys

args = sys.argv[1:]
output = args[0]
input_dir = args[1]
inputs = args[2:]

print("hadding files: ")
sumN = 0
files = []
for _f in inputs:
    f = input_dir + "/" + _f
    print(f)
    root_f = ROOT.TFile.Open(f, "READ")
    sumN += root_f.Get("Events").GetEntries()
    if root_f.Get("Events").GetEntries() >= 1:
        files.append(f)
print(sumN)
rdf = ROOT.RDataFrame("Events",files)
print(rdf.Count().GetValue())
rdf = rdf.Filter("flag_training")
rdf.Snapshot("Events", output)
