#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
 
#include "TChain.h"
#include "TFile.h"
#include "TTree.h"
#include "TString.h"
#include "TObjString.h"
#include "TSystem.h"
#include "TROOT.h"
 
#include "TMVA/Factory.h"
#include "TMVA/DataLoader.h"
#include "TMVA/Tools.h"
#include "TMVA/TMVAGui.h"

int BDT_Trainer_discrete_paraTuning(std::string mode, std::string year, std::string MX, std::string MY, std::vector<int> NTreeses, std::vector<float> MinNodeSizes, std::vector<float> Shrinkages, std::vector<float> BaggedSampleFractions, std::vector<int> nCutses,  std::vector<int> MaxDepthes, int randomSeed = 123456){
    TMVA::Tools::Instance();
    TString BKG_fname = "datasets/QCD_RegSig_" + mode + "_" + year + ".root";
    TString Signal_fname = "datasets/Signal_MX-" + MX + "_MY-" + MY + "_RegSig_"  + mode + "_" + year + ".root";
    std::cout<<"using SIGNAL file: "<<Signal_fname<<std::endl;
    std::cout<<"using BKG file: "<<BKG_fname<<std::endl;
    std::unique_ptr<TFile> BKG_file{TFile::Open(BKG_fname)};
    std::unique_ptr<TFile> Signal_file{TFile::Open(Signal_fname)};
    TTree *signalTree     = (TTree*)Signal_file->Get("Events");
    TTree *background     = (TTree*)BKG_file->Get("Events");
    int nSig = signalTree->GetEntries();
    std::string Filter = " (sample_ID == 2)";
    int nBKG = ROOT::RDataFrame("Events", BKG_fname).Filter(Filter.c_str()).Count().GetValue();
    std::cout<<"Total signal events: "<<signalTree->GetEntries()<<std::endl<<"Total signal events: "<<background->GetEntries()<<std::endl;
    TString outfileName("BDTs/TMVAC_optimization_MX" + MX + "_MY" + MY + "_" + mode + "_" + year + "_discrete.root");
    std::unique_ptr<TFile> outputFile{TFile::Open(outfileName, "RECREATE")};
    auto factory = std::make_unique<TMVA::Factory>(
      "TMVAClassification", outputFile.get(),
      "!V:!Silent:Color:DrawProgressBar:Transformations=I;D;P;G,D:AnalysisType=Classification");
    std::string dataset_name = "dataset_optimization_MX" + MX + "_MY" + MY + "_" + mode + "_" + year + "_discrete";
    TMVA::gConfig().GetIONames().fWeightFileDirPrefix = "BDTs";
    TMVA::gConfig().GetIONames().fWeightFileDir = "weights";
    auto dataloader_raii = std::make_unique<TMVA::DataLoader>(dataset_name.c_str());
    auto *dataloader = dataloader_raii.get();
    if ( mode == "1p1" ){
        dataloader->AddVariable( "val1p1_Delta_Y", 'F' );
        dataloader->AddVariable( "MassHiggsCandidate_regressed_shift", 'F' );
        dataloader->AddVariable( "val1p1_Tagger_H_decapitated", 'F' );
        dataloader->AddVariable( "val1p1_Tagger_Y_decapitated", 'F' );
        dataloader->AddSpectator( "val1p1_Tagger_H", 'F' );
        dataloader->AddSpectator( "val1p1_Tagger_Y", 'F' );
        dataloader->AddSpectator( "BDT_weight", 'F' );
        dataloader->AddSpectator( "sample_ID", 'I' );
    }
    else if ( mode == "2p1" ){
        dataloader->AddVariable( "MassHiggsCandidate_regressed_shift", 'F' );
        dataloader->AddVariable( "val2p1_Tagger_H_decapitated", 'F' );
        dataloader->AddVariable( "val2p1_Tagger_b_Y0_decapitated", 'F' );
        dataloader->AddVariable( "val2p1_Tagger_b_Y1_decapitated", 'F' );
        dataloader->AddVariable( "val2p1_Delta_Y", 'F' );
        dataloader->AddVariable( "val2p1_cosThetaStar", 'F' );
        dataloader->AddSpectator( "val2p1_Tagger_H", 'F' );
        dataloader->AddSpectator( "BDT_weight", 'F' );
        dataloader->AddSpectator( "val2p1_Tagger_b_Y0", 'F' );
        dataloader->AddSpectator( "val2p1_Tagger_b_Y1", 'F' );
        dataloader->AddSpectator( "sample_ID", 'I' );
    }
    Double_t signalWeight     = 1.0;
    Double_t backgroundWeight = 1.0;
    dataloader->AddSignalTree    ( signalTree,     signalWeight );
    dataloader->AddBackgroundTree( background, backgroundWeight );
    dataloader->SetBackgroundWeightExpression( "BDT_weight" );
    dataloader->SetSignalWeightExpression( "BDT_weight" );
    TCut mycuts = "";
    TCut mycutb = Filter.c_str();
    dataloader->PrepareTrainingAndTestTree( mycuts, mycutb, "nTrain_Signal="s + std::to_string(nSig * 7  / 10) + ":nTrain_Background="s + std::to_string(nBKG * 7  / 10) + ":SplitMode=Random:SplitSeed=" + std::to_string(randomSeed) + ":NormMode=EqualNumEvents:!V" );
    for (int i = 0; i < NTreeses.size(); i++)
    {
        std::string NTrees = std::to_string(NTreeses.at(i));
        std::string MinNodeSize = std::to_string(MinNodeSizes.at(i));
        std::string Shrinkage = std::to_string(Shrinkages.at(i));
        std::string BaggedSampleFraction = std::to_string(BaggedSampleFractions.at(i));
        std::string nCuts = std::to_string(nCutses.at(i));
        std::string MaxDepth = std::to_string(MaxDepthes.at(i));
        std::string config = "!H:!V:NTrees=" + NTrees + ":MinNodeSize=" + MinNodeSize + "%:BoostType=Grad:Shrinkage=" + Shrinkage + ":UseBaggedBoost:BaggedSampleFraction=" + BaggedSampleFraction + ":nCuts=" + nCuts + ":MaxDepth=" + MaxDepth;
        std::string val_name = "BDTG_" + NTrees + "_" + MinNodeSize + "_" + Shrinkage + "_" + BaggedSampleFraction + "_" + nCuts + "_" + MaxDepth;
        std::cout<<"Adding Config: "<< config << std::endl;
        factory->BookMethod( dataloader, TMVA::Types::kBDT, val_name.c_str(), config.c_str() );
    }
    factory->TrainAllMethods();
    factory->TestAllMethods();
    factory->EvaluateAllMethods();
    outputFile->Write();
    return 0;
}
