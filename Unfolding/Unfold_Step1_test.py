#!/usr/bin/env python
# ==============================================================================
#  File and Version Information:
#       $Id$
#  Author: 
#	   Yichen rerwote
#	   Mazuza Ghneimat based on an example
#          Jay Howarth <jhowarth@cern.ch> , based on an example from 
#          Tim Adye <T.J.Adye@rl.ac.uk>
# Usage:
# python myunfold.py do_particle do_systematics obs: ph_pt
# ==============================================================================

###-- Import all the things you need and helper modules etc --###
from ROOT import gRandom, gSystem, TH1, TH1D, TH1F, TH2D,  TLegend, TFile, TCanvas, TRandom3, SetOwnership, gROOT
from ROOT import RooUnfold, RooUnfoldResponse, RooUnfoldBayes #RooUnfoldSvd, TUnfold, BinByBin, Invert
from ROOT import RooUnfoldBinByBin
from ROOT import RooUnfoldSvd
import json
import sys
import  math
from py_helper        import *
import atlas_labels_13 as al
import unfold_helper as uh
import unfold_config as config
from unfold_config import *
import numpy as np
np.random.seed(1)

###-- Setup the ATLAS style for plotting --###
al.atlasStyle()
#gROOT.SetBatch(True)
gROOT.SetStyle("ATLAS")
gROOT.ForceStyle()
al.set_palette("green",99)
TH1.SetDefaultSumw2()

###-- Central information from the config files ---###
#files                 = files_13TeV_MC15_25ns
n_iter                = config.NUMBER_OF_ITERATIONS
do_particle           = False
do_parton             = False
do_systematics        = False
rebin                 = config.REBIN
observables           = config.OBSERVABLES
debug                 = True
channel               = CHANNELS

unfolding_input_file = TFile()
bootstrap_input_file_ejets = TFile()
bootstrap_input_file_mujets = TFile()
bootstrap_input_file_ee = TFile()
bootstrap_input_file_emu = TFile()
bootstrap_input_file_mumu = TFile()
arguments = sys.argv

prefit = PREFIT

###-- Setup a random number generator --###
random_gen = TRandom3(105200)

###-- Flags for program behaviour --###
if "do_parton" in str(arguments):
    print "generate_unfolding_input: Running Parton Level"
    do_parton = True
if "do_particle" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_particle = True
if not (do_parton or do_particle):
    print "ERROR: You must specify at least one truth level to make migration matrices!"
    print "       An format should be:"
    print "       > python unfold.py do_parton do_particle obs: top_pt"

systematics_to_run = []
if "do_systematics" in str(arguments):
    print "generate_unfolding_input: Running systematics"    
    do_systematics = True
    systematics_to_run = config.LIST_OF_SYSTEMATICS
    #systematics_to_run = config.SYSTEMATICS_MC

###-- Override default observables --###
if "obs:" in str(arguments):
    observables = []
    use_string = False
    for i in arguments:
        if use_string:
            print "Getting observable",i
            observables.append(config.get_observable(i))
            print config.get_observable(i)
            print "generate_unfolding_input: Adding observable ",str(i)                
        if i == "obs:":
            use_string = True ###-- Everything after this point is an observable to unclude --###
print "Running on observables: ",observables

#####define function to get nominal data - bkg
def get_datambkg(obs): 
   hist_name = obs.name
   if obs.name == "dR_lep_ph":
	hist_name = "dR_lept"

   chan_name = "ejets_"
   if channel == "dilepton":
       chan_name = "ee_";

   postfitstring = "_postFit"
   if prefit == True:
       postfitstring = ""
   else:
       hist_name = "h"
       chan_name = ""

   data		 = unfolding_input_file.Get(hist_name+"_"+chan_name+"Data")

   bkg_hf        = unfolding_input_file.Get(hist_name+"_"+chan_name+"hadronfakes"+postfitstring)
   bkg_ef        = unfolding_input_file.Get(hist_name+"_"+chan_name+"electronfakes"+postfitstring)
   if channel== "sinlepton" or channel== "ejets" or channel== "mujets":
            bkg_qcd  = unfolding_input_file.Get(hist_name+"_"+chan_name+"QCD"+postfitstring)
   if channel == "sinlepton" or channel== "ejets" or channel== "mujets":
            bkg_Vg   = unfolding_input_file.Get(hist_name+"_"+chan_name+"Wphoton"+postfitstring).Clone()
	    if prefit == True:
		bkg_Vg.Scale(0.63)
   if channel == "dilepton": bkg_Vg   = unfolding_input_file.Get(hist_name+"_"+chan_name+"Zphoton"+postfitstring)
   bkg_other    = unfolding_input_file.Get(hist_name+"_"+chan_name+"Other"+postfitstring)

   bkg = bkg_hf.Clone()
   bkg.Add(bkg_ef)
   if channel== "sinlepton" or channel== "ejets" or channel== "mujets":
            bkg.Add(bkg_qcd)
   bkg.Add(bkg_Vg)
   bkg.Add(bkg_other)
   output = data.Clone()
   output.Add(bkg, -1)

   output.SetDirectory(gROOT)
   return output

def get_bootstrap_datambkg(obs, syst, bs):
	hist_name = obs.name
	if obs.name == "dR_lep_ph":
		hist_name ="dR_lept"

	data_hist_name = obs.name
	if obs.name == "ph_pt":
    	    data_hist_name = "LeadPhPt"
    	if obs.name == "ph_eta":
    	    data_hist_name = "LeadPhEta"
    	if obs.name == "dR_lep_ph":
    	    data_hist_name = "LeadPhMinDrPhLep"
    	if obs.name == "dPhi_lep":
    	    data_hist_name = "DPhiLepLep"
    	if obs.name == "dEta_lep":
	    data_hist_name = "DEtaLepLep"

	bootstrap_data = TH1F()

	chan_name = "ejets_"
   	if channel == "dilepton":
   	    chan_name = "ee_";

	postfitstring = "_postFit"
   	if prefit == True:
   	    postfitstring = ""
	else:
   	    hist_name = "h"
   	    chan_name = ""

	bkg_nom_hf        = unfolding_input_file.Get(hist_name+"_"+chan_name+"hadronfakes"+postfitstring)
        bkg_nom_ef        = unfolding_input_file.Get(hist_name+"_"+chan_name+"electronfakes"+postfitstring)
  	if channel== "sinlepton" or channel== "ejets" or channel== "mujets":
		 bkg_nom_qcd  = unfolding_input_file.Get(hist_name+"_"+chan_name+"QCD"+postfitstring)
		 bkg_nom_Vg   = unfolding_input_file.Get(hist_name+"_"+chan_name+"Wphoton"+postfitstring).Clone()
		 if prefit == True:
		    bkg_nom_Vg.Scale(0.63)
        if channel == "dilepton": bkg_nom_Vg   = unfolding_input_file.Get(hist_name+"_"+chan_name+"Zphoton"+postfitstring)
        bkg_nom_other    = unfolding_input_file.Get(hist_name+"_"+chan_name+"Other"+postfitstring)
	
	bkg_nom = bkg_nom_hf.Clone()
	bkg_nom.Add(bkg_nom_ef)
	if channel== "sinlepton" or channel== "ejets" or channel== "mujets":
		bkg_nom.Add(bkg_nom_qcd)
	bkg_nom.Add(bkg_nom_Vg)
	bkg_nom.Add(bkg_nom_other)

	if channel == "sinlepton":
	    bootstrap_data = bootstrap_input_file_ejets.Get(data_hist_name+"_BS"+str(bs)+"_13TeV_CutSR_Data_CR1_ejets_BS_Nominal").Clone()
	    bootstrap_data.Add(bootstrap_input_file_mujets.Get(data_hist_name+"_BS"+str(bs)+"_13TeV_CutSR_Data_CR1_mujets_BS_Nominal"))
	else:
	    bootstrap_data = bootstrap_input_file_ee.Get(data_hist_name+"_BS"+str(bs)+"_13TeV_CutSR_Data_CR1_ee_BS_Nominal").Clone()
	    bootstrap_data.Add(bootstrap_input_file_emu.Get(data_hist_name+"_BS"+str(bs)+"_13TeV_CutSR_Data_CR1_emu_BS_Nominal"))
	    bootstrap_data.Add(bootstrap_input_file_mumu.Get(data_hist_name+"_BS"+str(bs)+"_13TeV_CutSR_Data_CR1_mumu_BS_Nominal"))

	bootstrap_data.Add(bkg_nom, -1)

	bootstrap_data.SetDirectory(gROOT)
        bootstrap_data.SetName("bootstrap_data_"+str(bs))
        return bootstrap_data

def unfold_result(obs=None, reco=None, response=None, debug=True, output_json=False, syst="nominal", truth_level="particle"):

    if not QUIET:
	print """ Unfolds a result """

    unfold_bayes = RooUnfoldBayes(response, reco, n_iter, False)
    unfold_bayes.SetVerbose(-1)
    #if QUIET:
    result = unfold_bayes.Hreco().Clone(obs.name + "_" + str(truth_level) + "_bayes_" + syst)

    errors = []
    for i in range(0, reco.GetNbinsX()):
        errors.append(unfold_bayes.Ereco(2)(i,i)**0.5)
#    for i in range(0, reco.GetNbinsX()):
#        for j in range(0, reco.GetNbinsX()):
#            #print i,j,unfold_bayes.Ereco(2)(i,j)
#            if not errors[i] == 0 and not errors[j] == 0:
#                correlation = unfold_bayes.Ereco(2)(i,j)/(errors[i]*errors[j])
#		print i, i, correlation

    #if output_json:
        #uh.generate_json_correlation(obs.name, syst, result, unfold_bayes.Ereco(2), file_path = "./Results_Step1/JSON/")

    #if not output_file == None:
    #    output_file.cd()
    #    result.Write()
    #    gROOT.cd()

    return result

def unfold(obs, unfold_level):
    if obs.name == "ph_pt":
	hist_name = "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_abseta"
    if obs.name == "dR_lep_ph":
	hist_name = "dR_ph_lep"
    if obs.name == "dPhi_lep":
	hist_name = "dphi_ll"
    if obs.name == "dEta_lep":
	hist_name = "deta_ll"

    if channel == "sinlepton":
	chan_name = "ljets"
    if channel == "dilepton":
	chan_name = "ll"

    train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_"+chan_name+"_truth")
    train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_"+chan_name+"_reco")
    migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_"+chan_name)
    response_matrix = RooUnfoldResponse(train_reco,  train_truth, migration_matrix)

    hist_data    = get_datambkg(obs=obs)  ###FROM JOSH
    hist_data.SetName("data_"+hist_name)
    hist_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_data, response=response_matrix, debug=True, output_json=True, syst="data", truth_level=unfold_level)

    for i in range(1, 2):
	hist_bootstrap_data_i    = get_bootstrap_datambkg(obs=obs, syst="nominal", bs=i) 
	hist_bootstrap_data_i.SetName("bootstrap_data_"+str(i)+"_"+hist_name+"_nominal")
	hist_bootstrap_data_i.Rebin(rebin)
	unfold_result(obs=obs, reco=hist_bootstrap_data_i, response=response_matrix, debug=True, output_json=False, syst="bootstrap_nominal_"+str(i), truth_level=unfold_level) 

###-- Piece of steering code that actually runs the unfolding --###
for obs in observables:
     hist_name = obs.name
     if obs.name == "dR_lep_ph": hist_name = "dR_lept"

     unfolding_train_file  = TFile("external/PL5_nominal.root", "READ")
     bootstrap_input_file_ejets = TFile("external/13TeV_CutSR_Data_CR1_ejets_BS_Nominal_Final05_BS.root", "READ")
     bootstrap_input_file_mujets = TFile("external/13TeV_CutSR_Data_CR1_mujets_BS_Nominal_Final05_BS.root", "READ")
     bootstrap_input_file_ee = TFile("external/13TeV_CutSR_Data_CR1_ee_BS_Nominal_Final05_BS.root", "READ")
     bootstrap_input_file_emu = TFile("external/13TeV_CutSR_Data_CR1_emu_BS_Nominal_Final05_BS.root", "READ")
     bootstrap_input_file_mumu = TFile("external/13TeV_CutSR_Data_CR1_mumu_BS_Nominal_Final05_BS.root", "READ")
     if channel == "sinlepton":
#	unfolding_input_file = TFile("/eos/user/j/jwsmith/ttgamma/plottingPipeline/v010/11_04_2018/singlelepton_fullFit_merged_C_Off/build/SR1_ejets_mujets_merged/ejets_mujets_merged/Histograms/"+hist_name+"_ejets_postFit.root")
	if prefit == True:
	    unfolding_input_file = TFile("/eos/user/j/jwsmith/ttgamma/plottingPipeline/v010/01_07_2018/singlelepton_fullFit_merged_C_Off_auto/build/SR1_ejets_mujets_merged/ejets_mujets_merged/Histograms/ejets_mujets_merged_"+hist_name+"_ejets_histos.root")
	else:
	    unfolding_input_file = TFile("/eos/user/j/jwsmith/ttgamma/plottingPipeline/v010/01_07_2018/singlelepton_fullFit_merged_C_Off_auto/build/SR1_ejets_mujets_merged/ejets_mujets_merged/Histograms/"+hist_name+"_ejets_postFit.root")


     if channel == "dilepton":
#	unfolding_input_file = TFile("/eos/user/j/jwsmith/ttgamma/plottingPipeline/v010/11_04_2018/dilepton_fullFit_merged_C_Off/build/SR1_ee_mumu_emu_merged/ee_mumu_emu_merged/Histograms/"+hist_name+"_ee_postFit.root", "READ")
	if prefit == True:
	    unfolding_input_file = TFile("/eos/user/j/jwsmith/ttgamma/plottingPipeline/v010/01_07_2018/dilepton_fullFit_merged_C_Off_auto/build/SR1_ee_mumu_emu_merged/ee_mumu_emu_merged/Histograms/ee_mumu_emu_merged_"+hist_name+"_ee_histos.root")
	else:
	    unfolding_input_file = TFile("/eos/user/j/jwsmith/ttgamma/plottingPipeline/v010/01_07_2018/dilepton_fullFit_merged_C_Off_auto/build/SR1_ee_mumu_emu_merged/ee_mumu_emu_merged/Histograms/"+hist_name+"_ee_postFit.root", "READ")

     if do_particle:
        unfold(obs, "particle")
     if do_parton:
        unfold(obs, "parton")
