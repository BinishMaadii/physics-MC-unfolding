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
	hist_name = "ph_drlph"
   if obs.name == "dPhi_lep":
        hist_name = "event_dphill"
   if obs.name == "dEta_lep":
        hist_name = "event_detall"

   chan_name = "ejets_"
   if channel == "dilepton":
       chan_name = "ee_";

   postfitstring = "_postFit"
   if prefit == True:
       postfitstring = ""
   else:
       hist_name = "h"
       chan_name = ""

   data		 = unfolding_input_file.Get(hist_name+"_Data")

   bkg_hf        = unfolding_input_file.Get(hist_name+"_Hfakes"+postfitstring)
   bkg_ef        = unfolding_input_file.Get(hist_name+"_Efakes"+postfitstring)
   bkg_prompty    = unfolding_input_file.Get(hist_name+"_Prompt_y"+postfitstring) # I should have to add Wty background here 

   bkg = bkg_hf.Clone()
   bkg.Add(bkg_ef)
   bkg.Add(bkg_prompty)
   output = data.Clone()
   output.Add(bkg, -1)
   ######################
   #apply f-factor which is: N_all_emu_only/(N_all_emu_only + N_all_non_emu)
#   tty    = unfolding_input_file.Get(hist_name+"_tty"+ postfitstring) 
#   Wty    = unfolding_input_file.Get(hist_name+"_Wty"+postfitstring)
#   sig_combined= tty.Clone()
#   sig_combined.Add(Wty)
#   bkg_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty"+postfitstring)
#   bkg_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty"+postfitstring)
#   bkg_other_combined = bkg_other_tty.Clone()
#   bkg_other_combined.Add(bkg_other_Wty)
#   tty_Wty_all = sig_combined.Clone()
#   tty_Wty_all.Add(bkg_other_combined) 
#   output.Divide(tty_Wty_all)
#   output.Multiply(sig_combined)
   #####################
   output.SetDirectory(gROOT)
   return output

###define function to get data - bkg but from asimov, so data = sig + bkg , for both nominal and syst. variations ##
def get_asimov_datambkg(obs, syst):
	hist_name = obs.name
	if obs.name == "dR_lep_ph":
		hist_name ="ph_drlph"
        if obs.name == "dPhi_lep":
                hist_name = "event_dphill"
        if obs.name == "dEta_lep":
                hist_name = "event_detall"

	pseudo_data = TH1F()

	chan_name = "ejets_"
   	if channel == "dilepton":
   	    chan_name = "ee_";

	postfitstring = "_postFit"
   	if prefit == True:
   	    postfitstring = ""
	else:
   	    hist_name = "h"
   	    chan_name = ""

        # This block is for unfolding the nominal (pseudo-data - Bkg) = (sig + Bkg - Bkg)
        # which is the benchmark we compare(subtract) to, for each systematics
        # i.e., (up - nominal) and (nominal - down)
        #***********************************************
        #  return [sig] with to be unfolded by [nominal] unfoldig machinary
        #***********************************************
	if syst == "nominal":
		bkg_nom_hf        = unfolding_input_file.Get(hist_name+"_Hfakes"+postfitstring)
        	bkg_nom_ef        = unfolding_input_file.Get(hist_name+"_Efakes"+postfitstring)
        	bkg_nom_prompty    = unfolding_input_file.Get(hist_name+"_Prompt_y"+postfitstring)
        	bkg_nom_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty"+postfitstring)
        	bkg_nom_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty"+postfitstring)

        	sig_nom_tty    = unfolding_input_file.Get(hist_name+"_tty"+postfitstring)
        	sig_nom_Wty    = unfolding_input_file.Get(hist_name+"_Wty"+postfitstring)
                sig_nom_combined     = sig_nom_tty.Clone()
		sig_nom_combined.Add(sig_nom_Wty)

		bkg_nom = bkg_nom_hf.Clone()
		bkg_nom.Add(bkg_nom_ef)
		bkg_nom.Add(bkg_nom_prompty)
		bkg_nom.Add(bkg_nom_other_tty)
		bkg_nom.Add(bkg_nom_other_Wty)
		mc_nom = bkg_nom.Clone()
		mc_nom.Add(sig_nom_combined)
		for i in range(0, mc_nom.GetNbinsX()+1):
	   		 mc_nom.SetBinError(i, math.sqrt(mc_nom.GetBinContent(i)))
                #####################################
                # here we use pesudo-data instead of real data
                # and we build it from all processes and subtract
                # from it non-xty Bkgs. Then we remove the 
                # tty_nonemu and Wty_nonemu using a fraction f
		pseudo_data = sig_nom_combined.Clone()
                bkg_nom_other_combined= bkg_nom_other_tty.Clone()
                bkg_nom_other_combined.Add(bkg_nom_other_Wty)
		pseudo_data.Add(bkg_nom_other_combined) # so from these 4 lines, I did not include the non-xty Bkgs 
                                                   # I only added all_emu + all_non-emu
                                                   # so it is like removing the non-xty Bkgs from pesuod-data(all_emu + all_non-emu + hfake + efake + ...) already!
                                                   # but we need also to remove the remaining part in the bkg which is the all_non-emu
                                                   # because the formula we calc. is (sig + Bkg - Bkg)
                                                   # and for that I do it by multiplying by the signal fraction (all_emu_only/(all_emu_only + all_non_emu))
                tty_Wty_all = sig_nom_combined.Clone()
                tty_Wty_all.Add(bkg_nom_other_combined) 
                pseudo_data.Multiply(sig_nom_combined)
                pseudo_data.Divide(tty_Wty_all)
                ######################################
        	for i in range(0, pseudo_data.GetNbinsX()+1):
                	pseudo_data.SetBinError(i,math.sqrt(pow(mc_nom.GetBinError(i),2)+pow(bkg_nom.GetBinError(i),2)))
        pseudo_data.SetDirectory(gROOT)
        pseudo_data.SetName("asimov_data_"+syst)
        return pseudo_data
'''
        # This block is for unfolding the xty(x: t, W) modeling (pseudo-data - Bkg') = (sig + Bkg - Bkg')
        #*****************************************************************************
        # return [(all_emu_only + all_non_emu) x f1'] in case of tty_modeling,  to be unfolded by [varied tty + nominal Wty] unfoldig machinary
        # where f1' = (tty_emu_only' + Wty_emu_only)/(tty_emu_only' + Wty_emu_only + tty_non-emu' + Wty_non-emu)
        # return [(all_emu_only + all_non_emu) x f2'] in case of Wty_modeling,  to be unfolded by [varied Wty + nominal tty] unfoldig machinary
        # where f2' = (tty_emu_only + Wty_emu_only')/(tty_emu_only + Wty_emu_only' + tty_non-emu + Wty_non-emu')
        #*****************************************************************************
	elif syst == "tty_410389_AFII_reference"  or syst == "tty_muR_Up" or syst == "tty_muR_Down" or syst == "tty_muF_Up" or \
             syst == "tty_muF_Down" or syst == "tty_var3c_Down" or syst == "tty_PS_model_Up" or "PDF" in syst or \
             syst == "Wty_muR_Up" or syst == "Wty_muR_Down" or syst == "Wty_muF_Up" or syst == "Wty_muF_Down" or \
             syst == "Wty_PS_model_Up" or syst == "Wty_xsec_unc_Up":
#                if "PDF" in syst:
#                    print (syst)
                # nominal
 		bkg_nom_hf        = unfolding_input_file.Get(hist_name+"_Hfakes"+postfitstring)
        	bkg_nom_ef        = unfolding_input_file.Get(hist_name+"_Efakes"+postfitstring)
        	bkg_nom_prompty    = unfolding_input_file.Get(hist_name+"_Prompt_y"+postfitstring)
        	bkg_nom_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty"+postfitstring)
        	bkg_nom_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty"+postfitstring)
        	sig_nom_tty    = unfolding_input_file.Get(hist_name+"_tty"+postfitstring)
        	sig_nom_Wty    = unfolding_input_file.Get(hist_name+"_Wty"+postfitstring)
                #Variation
        	sig_tty          = unfolding_input_file.Get(hist_name+"_tty_"+ syst)
                try:
                    sig_tty.Integral()
                except:
                    sig_tty        = unfolding_input_file.Get(hist_name+"_tty")
        	bkg_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty_" + syst)
                try:
                    bkg_other_tty.Integral()
                except:
                    bkg_other_tty        = unfolding_input_file.Get(hist_name+"_Other_tty")
        	sig_Wty          = unfolding_input_file.Get(hist_name+"_Wty_"+ syst)
                try:
                    sig_Wty.Integral()
                except:
                    sig_Wty        = unfolding_input_file.Get(hist_name+"_Wty")
        	bkg_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty_" + syst)
                try:
                    bkg_other_Wty.Integral()
                except:
                    bkg_other_Wty        = unfolding_input_file.Get(hist_name+"_Other_Wty")
                if(syst == "tty_410389_AFII_reference"): # since it is not a systematics
                                                         # its naming from TRex is different
        	    sig_tty    = unfolding_input_file.Get(hist_name+"_"+ syst)
        	    bkg_other_tty    = unfolding_input_file.Get(hist_name+"_Other_"+ syst)
                if(syst == "Wty_xsec_unc_Up"): # we do not change reco (after selection)
                                               # we only change events in migration matrix
                    sig_Wty        = unfolding_input_file.Get(hist_name+"_Wty")            
                    bkg_other_Wty        = unfolding_input_file.Get(hist_name+"_Other_Wty") 
                     
		bkg_nom = bkg_nom_hf.Clone()
		bkg_nom.Add(bkg_nom_ef)
		bkg_nom.Add(bkg_nom_prompty)
		bkg_nom.Add(bkg_nom_other_tty)
		bkg_nom.Add(bkg_nom_other_Wty)
		mc_nom = bkg_nom.Clone()
                sig_nom_combined     = sig_nom_tty.Clone()
		sig_nom_combined.Add(sig_nom_Wty)
		mc_nom.Add(sig_nom_combined)
		for i in range(0, mc_nom.GetNbinsX()+1):
	   		 mc_nom.SetBinError(i, math.sqrt(mc_nom.GetBinContent(i)))
                #####################################
                # here everything as the above block except
                # that for tty_modeling, we use the varied f1' = (tty_emu_only' + Wty_emu_only)/(tty_emu_only' + Wty_emu_only + tty_non-emu' + Wty_non-emu)
                # and for Wty_modeling, we use the varied f2' = (tty_emu_only + Wty_emu_only')/(tty_emu_only + Wty_emu_only' + tty_non-emu + Wty_non-emu')
		pseudo_data = sig_nom_combined.Clone()
                bkg_nom_other_combined= bkg_nom_other_tty.Clone()
                bkg_nom_other_combined.Add(bkg_nom_other_Wty)
		pseudo_data.Add(bkg_nom_other_combined) # so from these 4 lines, I did not include the non-xty Bkgs 
                                                        # I only added all_emu + all_non-emu
                                                        # so it is like removing the non-xty Bkgs from pesuod-data(all_emu + all_non-emu + hfake + efake + ...) already!
                                                        # but we need also to remove the remaining part in the bkg which is the all_non-emu
                                                        # because the formula we calc. is (sig + Bkg - Bkg)
                                                        # and for that I do it by multiplying by the signal fraction f1' or f2' 
                # for tty_modeling
                if syst == "tty_410389_AFII_reference"  or syst == "tty_muR_Up" or syst == "tty_muR_Down" or syst == "tty_muF_Up" or \
                   syst == "tty_muF_Down" or syst == "tty_var3c_Down" or syst == "tty_PS_model_Up" or "PDF" in syst: 
                        # (tty_emu_only' + Wty_emu_only)
                        sig_var_tty_nom_Wty = sig_tty.Clone()
                        sig_var_tty_nom_Wty.Add(sig_nom_Wty)
                        # all (tty_emu_only' + Wty_emu_only + tty_non-emu' + Wty_non-emu)
                        var_tty_nom_Wty_all = sig_var_tty_nom_Wty.Clone()
                        var_tty_nom_Wty_all.Add(bkg_other_tty) 
                        var_tty_nom_Wty_all.Add(bkg_nom_other_Wty) 

                        pseudo_data.Multiply(sig_var_tty_nom_Wty)
                        pseudo_data.Divide(var_tty_nom_Wty_all)
                # for Wty_modeling
                elif syst == "Wty_muR_Up" or syst == "Wty_muR_Down" or syst == "Wty_muF_Up" or syst == "Wty_muF_Down" or \
                     syst == "Wty_PS_model_Up" or syst == "Wty_xsec_unc_Up":
                          # (tty_emu_only + Wty_emu_only')
                          sig_nom_tty_var_Wty = sig_nom_tty.Clone()
                          sig_nom_tty_var_Wty.Add(sig_Wty)
                          # all (tty_emu_only + Wty_emu_only' + tty_non-emu + Wty_non-emu')
                          nom_tty_var_Wty_all = sig_nom_tty_var_Wty.Clone()
                          nom_tty_var_Wty_all.Add(bkg_nom_other_tty) 
                          nom_tty_var_Wty_all.Add(bkg_other_Wty) 

                          pseudo_data.Multiply(sig_nom_tty_var_Wty)
                          pseudo_data.Divide(nom_tty_var_Wty_all)

                ######################################
        	for i in range(0, pseudo_data.GetNbinsX()+1):
                	pseudo_data.SetBinError(i,math.sqrt(pow(mc_nom.GetBinError(i),2)+pow(bkg_nom.GetBinError(i),2))) 

        #This block is for Bkg modeling and experimental variations
        #*****************************************************************************
        # for bkg modeling, e.g., hfake
        # return [(all_emu_only + all_non_emu + non_xty_bkg' - non_xty_bkg) x f] to be unfolded by  [nominal] unfoldig machinary
        #*****************************************************************************
        #*****************************************************************************
        # for experimental syst, e.g., JES
        # return [(all_emu_only' + all_non_emu' + non_xty_bkg' - non_xty_bkg) x f] to be unfolded by [nominal] unfoldig machinary
        #*****************************************************************************
	else:
		###get postfit syst.#####
		bkg_hf        = unfolding_input_file.Get(hist_name+"_Hfakes_"+syst)
		try:
		    bkg_hf.Integral()
		except:
		    bkg_hf        = unfolding_input_file.Get(hist_name+"_Hfakes")
                bkg_ef        = unfolding_input_file.Get(hist_name+"_Efakes_"+syst)
		try:
		    bkg_ef.Integral()
		except:
		    bkg_ef        = unfolding_input_file.Get(hist_name+"_Efakes")
                bkg_prompty    = unfolding_input_file.Get(hist_name+"_Prompt_y_"+syst)
		try:
		    bkg_prompty.Integral()
		except:
		    bkg_prompty    = unfolding_input_file.Get(hist_name+"_Prompt_y")
                bkg_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty_"+syst)
		try:
		    bkg_other_tty.Integral()
		except:
		    bkg_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty")
                bkg_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty_"+syst)
		try:
		    bkg_other_Wty.Integral()
		except:
		    bkg_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty")
		sig_tty = unfolding_input_file.Get(hist_name+"_tty_"+syst)
		try:
		    sig_tty.Integral()
		except:
		    sig_tty = unfolding_input_file.Get(hist_name+"_tty")
                sig_Wty    = unfolding_input_file.Get(hist_name+"_Wty_"+syst)
		try:
		    sig_Wty.Integral()
		except:
		    sig_Wty    = unfolding_input_file.Get(hist_name+"_Wty")

                bkg = bkg_hf.Clone()
                bkg.Add(bkg_ef)
                bkg.Add(bkg_prompty)
                bkg.Add(bkg_other_tty)
                bkg.Add(bkg_other_Wty)

                mc = bkg.Clone() # this has now (non-xty' + all_non-emu) in case of Bkg modeling
                                 # or it is (non_xty' + al_non_emu') in case of experimental syst
                mc.Add(sig_tty)
                mc.Add(sig_Wty)
		for i in range(0, mc.GetNbinsX()+1):
	   		 mc.SetBinError(i, math.sqrt(mc.GetBinContent(i)))

		bkg_nom_hf        = unfolding_input_file.Get(hist_name+"_Hfakes"+postfitstring)
                bkg_nom_ef        = unfolding_input_file.Get(hist_name+"_Efakes"+postfitstring)
                bkg_nom_prompty    = unfolding_input_file.Get(hist_name+"_Prompt_y"+postfitstring)
  
                bkg_nom = bkg_nom_hf.Clone()
                bkg_nom.Add(bkg_nom_ef)
                bkg_nom.Add(bkg_nom_prompty)
		
		pseudo_data = mc.Clone()
		pseudo_data.Add(bkg_nom, -1) # here I subtract the nominal non-xty
                                             # what remain is to remove the non-emu-xty parts
                                             # and for that I multiply by signal factor f
                #####################################
                # here we use the nominal f factor = (tty_emu_only + Wty_emu_only)/(tty_emu_only + Wty_emu_only + tty_non-emu + Wty_non-emu)
                sig_nom_tty    = unfolding_input_file.Get(hist_name+"_tty"+postfitstring)
                sig_nom_Wty    = unfolding_input_file.Get(hist_name+"_Wty"+postfitstring)
                sig_nom_combined = sig_nom_tty.Clone()
                sig_nom_combined.Add(sig_nom_Wty) 
                bkg_nom_other_tty    = unfolding_input_file.Get(hist_name+"_Other_tty"+postfitstring)
                bkg_nom_other_Wty    = unfolding_input_file.Get(hist_name+"_Other_Wty"+postfitstring)
                all_tty_Wty_nom_combined = sig_nom_combined.Clone()
                all_tty_Wty_nom_combined.Add(bkg_nom_other_tty)
                all_tty_Wty_nom_combined.Add(bkg_nom_other_Wty)
                pseudo_data.Multiply(sig_nom_combined)
                pseudo_data.Divide(all_tty_Wty_nom_combined)
                ######################################

                for i in range(1, pseudo_data.GetNbinsX()):
                        pseudo_data.SetBinError(i,math.sqrt(pow(mc.GetBinError(i),2)+pow(bkg_nom.GetBinError(i),2)))	


	pseudo_data.SetDirectory(gROOT)
        pseudo_data.SetName("asimov_data_"+syst)
        return pseudo_data
'''
def unfold_result(obs=None, reco=None, response=None, debug=True, output_json=False, syst="nominal", output_file=None, truth_level="particle"):

    if not QUIET:
	print """ Unfolds a result """

    unfold_bayes = RooUnfoldBayes(response, reco, n_iter, False)
    if QUIET:
	unfold_bayes.SetVerbose(-1)
    result = unfold_bayes.Hreco().Clone(obs.name + "_" + str(truth_level) + "_bayes_" + syst)   ##writing the unfolded distribution

    if output_json:
        uh.generate_json_correlation(obs.name, syst, result, unfold_bayes.Ereco(2), file_path = "Results_Step1/JSON/")  ##writing covariance matrix using full cov. mtx. option Ereco(2)

    if not output_file == None:
        output_file.cd()
        result.Write()
        gROOT.cd()

    return result

def unfold(obs, unfold_level, output_file):
    if obs.name == "ph_pt":
	hist_name = "ph_pt"
        new_hist_name= "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_eta"
        new_hist_name= "ph_eta"
    if obs.name == "dR_lep_ph":
	hist_name = "ph_drlph"
        new_hist_name= "min_dRly"
    if obs.name == "dPhi_lep":
	hist_name = "event_dphill"
        new_hist_name= "dPhill"
    if obs.name == "dEta_lep":
	hist_name = "event_detall"
        new_hist_name= "dEtall"

    if channel == "sinlepton":
	chan_name = "ljets"
    if channel == "dilepton":
	chan_name = "ll"

    if not QUIET:
	print "Running systematics of nominal_tty_nominal_Wty"

    train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_nominal_Wty")
    train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_nominal_Wty")
    migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_nominal_Wty")
    response_matrix = RooUnfoldResponse(train_reco,  train_truth, migration_matrix)

    hist_data    = get_datambkg(obs=obs)  ###FROM JOSH
    hist_data.SetName("data_"+hist_name)
    hist_data.Rebin(rebin)
    hist_asimov_data    = get_asimov_datambkg(obs=obs, syst="nominal") 
    hist_asimov_data.SetName("asimov_data_"+hist_name+"_nominal")
    hist_asimov_data.Rebin(rebin)

###-- Write the basic output histograms before unfolding--###
    output_file.cd()
    hist_data.Write()
#    hist_asimov_data.Write()
    migration_matrix.Write()
    gROOT.cd()

    ###-- Unfold data --###
    unfold_result(obs=obs, reco=hist_data, response=response_matrix, debug=True, output_json=True, syst="data", output_file=output_file, truth_level=unfold_level)

    ###----unfold asimov nomnial --########
    unfold_result(obs=obs, reco=hist_asimov_data, response=response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 
'''

    ###----unfold asimov for signal modelling --########
###################################################
    variations = [
"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "45", "46", "47", "48", "49", "50", "51", "52", "53", "54", "56", "57", "58", "59", "60", "61", "62", "63", "64", "65", "67", "68", "69", "70", "71", "72", "73", "74", "75", "76", "78", "79", "80", "81", "82", "83", "84", "85", "86", "87", "89", "90", "91", "92", "93", "94", "95", "96", "97", "98", "100", "101", "102", "103", "104", "105", "106", "107", "108"
    ]
    for entry in variations:
	if not QUIET:
	    print "Running systematics of PDF_tty_nominal_Wty"
#	    print entry

	tmp_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_PDF"+ entry + "_tty_nominal_Wty")
    	tmp_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_PDF"+ entry + "_tty_nominal_Wty")
    	tmp_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_PDF"+ entry + "_tty_nominal_Wty")
    	tmp_response_matrix = RooUnfoldResponse(tmp_train_reco,  tmp_train_truth, tmp_migration_matrix)
#        print(entry.zfill(3)) 
        hist_asimov_data = get_asimov_datambkg(obs, "tty_PDF_var_" + entry.zfill(3) + "_Up" )
        hist_asimov_data.Rebin(rebin)
	unfold_result(obs=obs, reco=hist_asimov_data, response=tmp_response_matrix, debug=True, output_json=False, syst="asimov_PDF"+entry+"_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 
#####################################################

#    if not QUIET:
#	print "Running MC stat sys"
#    for  i in range(0, train_truth.GetNbinsX()):
#	for  j in range(0, train_truth.GetNbinsX()):
#	    for k in range(0,200):
#		fluctuated_migration_matrix = migration_matrix.Clone()
#    	    	bin_evt = fluctuated_migration_matrix.GetBinContent(i+1,j+1)
#    	    	new_bin_evt = np.random.poisson(bin_evt/0.0008427)
#		new_bin_evt *= 0.0008427
#    	    	fluctuated_migration_matrix.SetBinContent(i+1,j+1,new_bin_evt)
#    	    	nominal_int = migration_matrix.Integral();
#    	    	fluctuated_int = fluctuated_migration_matrix.Integral()
#    	    	scale = nominal_int/fluctuated_int
#    	    	fluctuated_migration_matrix.Scale(scale)
    
#    	    	fluctuated_response_matrix = RooUnfoldResponse(train_reco,  train_truth, fluctuated_migration_matrix)
#    	    	unfold_result(obs=obs, reco=hist_asimov_data, response=fluctuated_response_matrix, debug=True, output_json=False, syst="asimov_MCStat_"+str(i)+"_"+str(j)+"_"+str(k), output_file=output_file, truth_level=unfold_level)
    
############################################
    if not QUIET:
	print "Running systematics of AFII_tty_nominal_Wty (reference for Herwig7_tty_nominal_Wty and var3c_tty_nominal_Wty)"

    AFII_tty_nominal_Wty_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_AFII_tty_nominal_Wty")
    AFII_tty_nominal_Wty_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_AFII_tty_nominal_Wty")
    AFII_tty_nominal_Wty_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_AFII_tty_nominal_Wty")
    AFII_tty_nominal_Wty_response_matrix  = RooUnfoldResponse(AFII_tty_nominal_Wty_train_reco, AFII_tty_nominal_Wty_train_truth, AFII_tty_nominal_Wty_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_410389_AFII_reference")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=AFII_tty_nominal_Wty_response_matrix, debug=True, output_json=False, syst="asimov_AFII_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 
################################################
############################################
    if not QUIET:
	print "Running systematics of Herwig7_tty_nominal_Wty"

    PS_tty_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_Herwig7_tty_nominal_Wty")
    PS_tty_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_Herwig7_tty_nominal_Wty")
    PS_tty_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_Herwig7_tty_nominal_Wty")
    PS_tty_response_matrix = RooUnfoldResponse(PS_tty_train_reco, PS_tty_train_truth, PS_tty_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_PS_model_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=PS_tty_response_matrix, debug=True, output_json=False, syst="asimov_Herwig7_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 
################################################
############################################
#    Since tty_rad_up and tty_rad_down move in same
#    direction, I take only the largest, i.e., tty_rad_down
#    and I symmterize it in 2nd step

    if not QUIET:
	print "Running systematics of var3c_Dn_tty_nominal_Wty"

    tty_rad_Dn_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_var3c_Dn_tty_nominal_Wty")
    tty_rad_Dn_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_var3c_Dn_tty_nominal_Wty") 
    tty_rad_Dn_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_var3c_Dn_tty_nominal_Wty")
    tty_rad_Dn_response_matrix = RooUnfoldResponse(tty_rad_Dn_train_reco, tty_rad_Dn_train_truth, tty_rad_Dn_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_var3c_Down")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=tty_rad_Dn_response_matrix, debug=True, output_json=False, syst="asimov_var3c_Dn_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 
################################################
############################################
    if not QUIET:
	print "Running systematics of muR_Up_tty_nominal_Wty"

    tty_muR_Up_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_muR_Up_tty_nominal_Wty")
    tty_muR_Up_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_muR_Up_tty_nominal_Wty") 
    tty_muR_Up_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_muR_Up_tty_nominal_Wty") 
    tty_muR_Up_response_matrix = RooUnfoldResponse(tty_muR_Up_train_reco, tty_muR_Up_train_truth, tty_muR_Up_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_muR_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=tty_muR_Up_response_matrix, debug=True, output_json=False, syst="asimov_muR_Up_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 

    if not QUIET:
	print "Running systematics of muR_Dn_tty_nominal_Wty"

    tty_muR_Dn_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_muR_Dn_tty_nominal_Wty")
    tty_muR_Dn_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_muR_Dn_tty_nominal_Wty") 
    tty_muR_Dn_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_muR_Dn_tty_nominal_Wty") 
    tty_muR_Dn_response_matrix = RooUnfoldResponse(tty_muR_Dn_train_reco, tty_muR_Dn_train_truth, tty_muR_Dn_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_muR_Down")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=tty_muR_Dn_response_matrix, debug=True, output_json=False, syst="asimov_muR_Dn_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 
################################################
############################################
    if not QUIET:
	print "Running systematics of muF_Up_tty_nominal_Wty"

    tty_muF_Up_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_muF_Up_tty_nominal_Wty")
    tty_muF_Up_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_muF_Up_tty_nominal_Wty") 
    tty_muF_Up_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_muF_Up_tty_nominal_Wty") 
    tty_muF_Up_response_matrix = RooUnfoldResponse(tty_muF_Up_train_reco, tty_muF_Up_train_truth, tty_muF_Up_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_muF_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=tty_muF_Up_response_matrix, debug=True, output_json=False, syst="asimov_muF_Up_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 

    if not QUIET:
	print "Running systematics of muF_Dn_tty_nominal_Wty"

    tty_muF_Dn_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_muF_Dn_tty_nominal_Wty")
    tty_muF_Dn_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_muF_Dn_tty_nominal_Wty") 
    tty_muF_Dn_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_muF_Dn_tty_nominal_Wty") 
    tty_muF_Dn_response_matrix = RooUnfoldResponse(tty_muF_Dn_train_reco, tty_muF_Dn_train_truth, tty_muF_Dn_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "tty_muF_Down")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=tty_muF_Dn_response_matrix, debug=True, output_json=False, syst="asimov_muF_Dn_tty_nominal_Wty", output_file=output_file, truth_level=unfold_level) 

################################################
#   Wty modeling
################################################
############################################
    if not QUIET:
        print "Running systematics of nominal_tty_muR_Up_Wty"

    Wty_muR_Up_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_muR_Up_Wty")
    Wty_muR_Up_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_muR_Up_Wty")
    Wty_muR_Up_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_muR_Up_Wty")
    Wty_muR_Up_response_matrix = RooUnfoldResponse(Wty_muR_Up_train_reco, Wty_muR_Up_train_truth, Wty_muR_Up_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "Wty_muR_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=Wty_muR_Up_response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_muR_Up_Wty", output_file=output_file, truth_level=unfold_level)

    if not QUIET:
        print "Running systematics of nominal_tty_muR_Dn_Wty"

    Wty_muR_Dn_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_muR_Dn_Wty")
    Wty_muR_Dn_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_muR_Dn_Wty")
    Wty_muR_Dn_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_muR_Dn_Wty")
    Wty_muR_Dn_response_matrix = RooUnfoldResponse(Wty_muR_Dn_train_reco, Wty_muR_Dn_train_truth, Wty_muR_Dn_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "Wty_muR_Down")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=Wty_muR_Dn_response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_muR_Dn_Wty", output_file=output_file, truth_level=unfold_level)

    if not QUIET:
        print "Running systematics of nominal_tty_muF_Up_Wty"

    Wty_muF_Up_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_muF_Up_Wty")
    Wty_muF_Up_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_muF_Up_Wty")
    Wty_muF_Up_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_muF_Up_Wty")
    Wty_muF_Up_response_matrix = RooUnfoldResponse(Wty_muF_Up_train_reco, Wty_muF_Up_train_truth, Wty_muF_Up_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "Wty_muF_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=Wty_muF_Up_response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_muF_Up_Wty", output_file=output_file, truth_level=unfold_level)

    if not QUIET:
        print "Running systematics of nominal_tty_muF_Dn_Wty"

    Wty_muF_Dn_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_muF_Dn_Wty")
    Wty_muF_Dn_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_muF_Dn_Wty")
    Wty_muF_Dn_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_muF_Dn_Wty")
    Wty_muF_Dn_response_matrix = RooUnfoldResponse(Wty_muF_Dn_train_reco, Wty_muF_Dn_train_truth, Wty_muF_Dn_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "Wty_muF_Down")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=Wty_muF_Dn_response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_muF_Dn_Wty", output_file=output_file, truth_level=unfold_level)

############################################
    if not QUIET:
	print "Running systematics of nominal_tty_Herwig7_Wty"

    PS_Wty_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_Herwig7_Wty")
    PS_Wty_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_Herwig7_Wty")
    PS_Wty_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_Herwig7_Wty")
    PS_Wty_response_matrix = RooUnfoldResponse(PS_Wty_train_reco, PS_Wty_train_truth, PS_Wty_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "Wty_PS_model_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=PS_Wty_response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_Herwig7_Wty", output_file=output_file, truth_level=unfold_level) 
################################################
############################################
    if not QUIET:
	print "Running systematics of nominal_tty_xsec_unc_Up_Wty"

    xsec_unc_Up_Wty_train_truth      = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_xsec_unc_Up_Wty")
    xsec_unc_Up_Wty_train_reco       = combine_tty_wty.Get("h_"+new_hist_name+"_reco_combine_nominal_tty_xsec_unc_Up_Wty")
    xsec_unc_Up_Wty_migration_matrix = combine_tty_wty.Get("h_"+new_hist_name+"_mig_mtx_combine_nominal_tty_xsec_unc_Up_Wty")
    xsec_unc_Up_Wty_response_matrix = RooUnfoldResponse(xsec_unc_Up_Wty_train_reco, xsec_unc_Up_Wty_train_truth, xsec_unc_Up_Wty_migration_matrix)
    hist_asimov_data = get_asimov_datambkg(obs, "Wty_xsec_unc_Up")
    hist_asimov_data.Rebin(rebin)
    unfold_result(obs=obs, reco=hist_asimov_data, response=xsec_unc_Up_Wty_response_matrix, debug=True, output_json=False, syst="asimov_nominal_tty_xsec_unc_Up_Wty", output_file=output_file, truth_level=unfold_level) 
################################################
################################################
    if channel == "dilepton":
	if not QUIET:
	    print "Running systematics of BKG modeling"  
    	entries = [
                   "ttbar_muR_shape_Shape_Up",
                   "ttbar_muR_shape_Shape_Down", 
                   "ttbar_muF_shape_Shape_Up",
                   "ttbar_muF_shape_Shape_Down", 
                   "ttbar_var3c_shape_Shape_Up",
                   "ttbar_var3c_shape_Shape_Down", 
                   "ttbar_hdamp_shape_Shape_Up",
                   "ttbar_hdamp_shape_Shape_Down", 
                   "ttbar_PS_model_shape_Shape_Up",
                   "ttbar_PS_model_shape_Shape_Down", 
                   "Hfakes_norm_Up",
                   "Hfakes_norm_Down", 
                   "Efakes_norm_Up",
                   "Efakes_norm_Down", 
                   "Prompt_y_norm_Up",
                   "Prompt_y_norm_Down" 
                  ]
    	for syst in entries:
		if not QUIET:
		    print "running", syst
    	        hist_asimov_data = get_asimov_datambkg(obs, syst)
    	        hist_asimov_data.Rebin(rebin)
    	        result_syst = unfold_result(obs=obs, reco=hist_asimov_data, response=response_matrix,
    	                                 debug=True, output_json=False, syst="asimov_"+syst,
    	                                 output_file=output_file, truth_level=unfold_level)
    ###-- Now unfold the systematic uncertainties --###
    for syst in systematics_to_run:
	if not QUIET:
	    print "Running systematic:", syst
	
	if "Up" in syst or "Down" in syst:
	    hist_asimov_data = get_asimov_datambkg(obs, syst)
	    hist_asimov_data.Rebin(rebin)
            unfold_result(obs=obs, reco=hist_asimov_data, response=response_matrix, debug=True, output_json=False, syst="asimov_"+syst, output_file=output_file, truth_level=unfold_level)
	else:
	    continue

'''


###-- Piece of steering code that actually runs the unfolding --###
for obs in observables:
     hist_name = obs.name
     if obs.name == "dR_lep_ph": hist_name = "ph_drlph"
     if obs.name == "dPhi_lep": hist_name = "event_dphill"
     if obs.name == "dEta_lep": hist_name = "event_detall"

     if obs.name == "ph_eta":
         unfolding_input_file = TFile("/afs/cern.ch/user/j/jmeshrek/public/forBinish/30_03_20_unfolding_inputs_rootfiles/output-emu-SR-combined-tty-wty-scenario-eight-bins-eta_"+hist_name+"_histos.root")
     else:
         unfolding_input_file = TFile("/afs/cern.ch/user/j/jmeshrek/public/forBinish/30_03_20_unfolding_inputs_rootfiles/output-emu-SR-combined-tty-wty-scenario_"+hist_name+"_histos.root")

     combine_tty_wty   = TFile("/afs/cern.ch/user/j/jmeshrek/public/forBinish/30_03_20_unfolding_inputs_rootfiles/combine_tty_wty.root", "READ")

     output_file = TFile("./Results_Step1/" + obs.name + "_data_" + channel + "_"+str(n_iter) + "itr.root", "RECREATE")

     if do_particle:
        unfold(obs, "particle", output_file)
	print "all results writen to "
	print output_file
     if do_parton:
        unfold(obs, "parton", output_file)
	print "all results writen to "
	print output_file
     output_file.Close()
