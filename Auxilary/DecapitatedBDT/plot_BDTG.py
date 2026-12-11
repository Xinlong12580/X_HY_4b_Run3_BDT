#Author: Beikun Fan
import ROOT
import os
from argparse import ArgumentParser

ROOT.gROOT.SetBatch(True)

parser = ArgumentParser()
parser.add_argument('--mode', dest='mode', required=True)
parser.add_argument('--year', dest='year', required=True)
parser.add_argument('--mx', type=str, dest='mx',action='store', required=True)
parser.add_argument('--my', type=str, dest='my',action='store', required=True)
args = parser.parse_args()

root_file = f"BDTs/TMVAC_MX{args.mx}_MY{args.my}_{args.mode}_{args.year}_discrete.root"
dataset = f"dataset_MX{args.mx}_MY{args.my}_{args.mode}_{args.year}_discrete"
method = f"BDTG_{args.mode}_{args.year}"

if not os.path.exists(root_file):
    print(f"Error: {root_file} not found!")
    exit(1)

f = ROOT.TFile.Open(root_file, "READ")
dir_path = f"{dataset}/Method_BDT/{method}"
d = f.Get(dir_path)

if not d:
    print(f"Error: Could not find directory {dir_path} in {root_file}")
    exit(1)

h_test_S = d.Get(f"MVA_{method}_S")
h_test_B = d.Get(f"MVA_{method}_B")

c = ROOT.TCanvas("c", "BDT Output", 800, 600)
c.SetBottomMargin(0.12)
c.SetLeftMargin(0.12)

h_test_S.SetLineColor(ROOT.kBlue)
h_test_S.SetLineWidth(2)
h_test_S.SetFillColorAlpha(ROOT.kBlue, 0.4)

h_test_B.SetLineColor(ROOT.kRed)
h_test_B.SetLineWidth(2)
h_test_B.SetFillColorAlpha(ROOT.kRed, 0.4)

if h_test_S.Integral() > 0: h_test_S.Scale(1.0/h_test_S.Integral())
if h_test_B.Integral() > 0: h_test_B.Scale(1.0/h_test_B.Integral())

max_y = max(h_test_S.GetMaximum(), h_test_B.GetMaximum())
h_test_S.SetMaximum(max_y * 1.3)
h_test_S.SetTitle(f"BDT Classifier Output (MX {args.mx}GeV MY {args.my}GeV {args.mode} {args.year})")
h_test_S.SetStats(0)

h_test_S.GetXaxis().SetTitle("BDT Response")
h_test_S.GetXaxis().SetTitleSize(0.045)
h_test_S.GetXaxis().SetTitleOffset(1.1)

h_test_S.GetYaxis().SetTitle("Normalized Arbitrary Units")
h_test_S.GetYaxis().SetTitleSize(0.045)
h_test_S.GetYaxis().SetTitleOffset(1.2)

h_test_S.Draw("HIST")
h_test_B.Draw("HIST SAME")

leg = ROOT.TLegend(0.65, 0.75, 0.88, 0.88)
leg.AddEntry(h_test_S, "Signal", "F")
leg.AddEntry(h_test_B, "Background", "F")
leg.SetBorderSize(0)
leg.Draw()

out_name = f"BDT_plots/BDT_Output_{args.mx}_{args.my}_{args.mode}_{args.year}.png"
c.SaveAs(out_name)
print(f"Saved: {out_name}")
