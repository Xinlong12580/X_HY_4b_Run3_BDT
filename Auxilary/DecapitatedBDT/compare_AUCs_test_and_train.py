import ROOT
import matplotlib.pyplot as plt
import pickle
from argparse import ArgumentParser
parser=ArgumentParser()
parser.add_argument('--mode', type=str, dest='mode',action='store', required=True)
parser.add_argument('--year', type=str, dest='year',action='store', required=True)
parser.add_argument('--mx', type=str, dest='mx',action='store', required=True)
parser.add_argument('--my', type=str, dest='my',action='store', required=True)
args = parser.parse_args()
f = ROOT.TFile.Open(f"BDTs/TMVAC_MX{args.mx}_MY{args.my}_{args.mode}_{args.year}_discrete.root", "READ")
BDT_dir = f.Get(f"dataset_MX{args.mx}_MY{args.my}_{args.mode}_{args.year}_discrete/Method_BDT/BDTG_{args.mode}_{args.year}")
h_test = BDT_dir.Get(f"MVA_BDTG_{args.mode}_{args.year}_rejBvsS") 
h_train = BDT_dir.Get(f"MVA_BDTG_{args.mode}_{args.year}_trainingRejBvsS") 
AUC_test = 0.
X_test = []
Y_test = []
for i in range(h_test.GetNbinsX()):
    area = (h_test.GetXaxis().GetBinUpEdge(i + 1) - h_test.GetXaxis().GetBinLowEdge(i + 1)) * h_test.GetBinContent(i+1)
    AUC_test += area
    X_test.append((h_test.GetXaxis().GetBinUpEdge(i + 1) + h_test.GetXaxis().GetBinLowEdge(i + 1))  / 2)
    Y_test.append(h_test.GetBinContent(i+1))

AUC_train = 0.
X_train = []
Y_train = []
for i in range(h_train.GetNbinsX()):
    area = (h_train.GetXaxis().GetBinUpEdge(i + 1) - h_train.GetXaxis().GetBinLowEdge(i + 1)) * h_train.GetBinContent(i+1)
    AUC_train += area
    X_train.append((h_train.GetXaxis().GetBinUpEdge(i + 1) + h_train.GetXaxis().GetBinLowEdge(i + 1))  / 2)
    Y_train.append(h_train.GetBinContent(i+1))

fig = plt.figure(figsize= (10, 6))

ax = fig.add_subplot(1,1,1)      
ax.set_xlabel("Signal Efficiency")
ax.set_ylabel("Background Rejection Rate")
ax.plot(X_test, Y_test, label = f"testing set, AUC = {AUC_test:.2f}")
ax.plot(X_train, Y_train, label = f"training set, AUC = {AUC_train:.2f}")
ax.legend()
fig.savefig(f"BDT_plots/ROCs_train_test_{args.mode}_{args.year}_MX{args.mx}_MY{args.my}.png")
