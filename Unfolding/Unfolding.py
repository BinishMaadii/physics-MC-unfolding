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
from ROOT import gRandom, gSystem, TH1, TH1D, TH1F, TH2D,  TLegend, TFile, TCanvas, TRandom3, SetOwnership, gROOT, TText
import json
import sys
import  math
from py_helper        import *
import atlas_labels_13 as al
import unfold_helper as uh
import unfold_config as config
from unfold_config import *

###-- Central information from the config files ---###
#files                 = files_13TeV_MC15_25ns
do_particle           = False
do_parton             = False
rebin                 = config.REBIN
observables           = config.OBSERVABLES
debug                 = True
channel               = CHANNELS

unfolding_input_file = TFile()
arguments = sys.argv

prefit = PREFIT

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

def doplot(obs, unfold_level):
    if obs.name == "ph_pt":
	hist_name = "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
	#hist_name = "ph_drlph" ph_dRly
	hist_name = "ph_dRly"
    if obs.name == "dPhi_lep":
	hist_name = "event_dphill"
    if obs.name == "dEta_lep":
	hist_name = "event_detall"

    if channel == "sinlepton":
	chan_name = "ljets"
    if channel == "dilepton":
	chan_name = "ll"

    if(hist_name == "ph_drlph"):
        train_truth      = unfolding_train_file.Get("h_min_dRlyNominal_"+chan_name+"_truth_full_weighted_ttgamma_nominal_emuonly.410389")
        train_reco       = unfolding_train_file.Get("h_min_dRlyNominal_"+chan_name+"_reco_full_weighted_ttgamma_nominal_emuonly.410389")
        migration_matrix = unfolding_train_file.Get("h2_min_dRlyNominal_"+chan_name+"_full_weighted_ttgamma_nominal_emuonly.410389")
    elif(hist_name == "event_dphill"):
        train_truth      = unfolding_train_file.Get("h_dPhillNominal_"+chan_name+"_truth_full_weighted_ttgamma_nominal_emuonly.410389")
        train_reco       = unfolding_train_file.Get("h_dPhillNominal_"+chan_name+"_reco_full_weighted_ttgamma_nominal_emuonly.410389")
        migration_matrix = unfolding_train_file.Get("h2_dPhillNominal_"+chan_name+"_full_weighted_ttgamma_nominal_emuonly.410389")
    elif(hist_name == "event_detall"):
        train_truth      = unfolding_train_file.Get("h_dEtallNominal_"+chan_name+"_truth_full_weighted_ttgamma_nominal_emuonly.410389")
        train_reco       = unfolding_train_file.Get("h_dEtallNominal_"+chan_name+"_reco_full_weighted_ttgamma_nominal_emuonly.410389")
        migration_matrix = unfolding_train_file.Get("h2_dEtallNominal_"+chan_name+"_full_weighted_ttgamma_nominal_emuonly.410389")
    else:
	if(hist_name == "ph_pt"):
	  	train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_ttgamma_nominal")
	else:
		train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted") 

#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_ttgamma_nominal")   
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_DOWN_ttgamma_nominal")   
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_DOWN_ttgamma_nominal")

#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_UP_ttgamma_nominal")  
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_UP_ttgamma_nominal")





#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index0")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index0")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index1")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index1")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index2")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index2")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index3")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index3")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index4")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index4")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index5")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index5")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index6")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index6")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index7")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index7")


        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index8")
        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index8")




#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index0")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index0")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index1")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index1")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index2")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index2")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index3")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index3")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index4")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index4")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index5")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index5")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index6")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index6")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index7")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index7")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index8")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_B_DOWN_index8")



##################


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index0")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index0")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index1")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index1")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index2")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index2")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index3")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_UP_index3")





#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index0")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index0")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index1")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index1")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index2")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index2")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index3")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_C_DOWN_index3")



#############





#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index0")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index0")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index1")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index1")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index2")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index2")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index3")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_UP_index3")

########

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index0")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index0")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index1")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index1")

#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index2")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index2")


#        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index3")
#        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index3")









#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_pileup_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_pileup_UP_ttgamma_nominal")

#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_pileup_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_pileup_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_photonSF_effIso_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_photonSF_effIso_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_photonSF_effIso_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_photonSF_effIso_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_photonSF_ID_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_photonSF_ID_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_photonSF_ID_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_photonSF_ID_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_jvt_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_jvt_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_jvt_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_jvt_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_Trigger_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_Trigger_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_Trigger_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_Trigger_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_Reco_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_Reco_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_Reco_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_Reco_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_ID_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_ID_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_ID_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_ID_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_Isol_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_Isol_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_EL_SF_Isol_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_EL_SF_Isol_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Trigger_STAT_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Trigger_STAT_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Trigger_STAT_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Trigger_STAT_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Trigger_SYST_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Trigger_SYST_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Trigger_SYST_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Trigger_SYST_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_ID_STAT_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_ID_STAT_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_ID_STAT_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_ID_STAT_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_ID_SYST_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_ID_SYST_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_ID_SYST_DOWN_ttgamma_nominal") # forgotten 
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_ID_SYST_DOWN_ttgamma_nominal") # forgotten 


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Isol_STAT_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Isol_STAT_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Isol_STAT_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Isol_STAT_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Isol_SYST_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Isol_SYST_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_Isol_SYST_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_Isol_SYST_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_TTVA_STAT_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_TTVA_STAT_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_TTVA_STAT_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_TTVA_STAT_DOWN_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_TTVA_SYST_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_TTVA_SYST_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_leptonSF_MU_SF_TTVA_SYST_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_leptonSF_MU_SF_TTVA_SYST_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_bTagSF_DL1r_77_extrapolation_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_bTagSF_DL1r_77_extrapolation_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_bTagSF_DL1r_77_extrapolation_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_bTagSF_DL1r_77_extrapolation_DOWN_ttgamma_nominal")



#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_bTagSF_DL1r_77_extrapolation_from_charm_UP_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_bTagSF_DL1r_77_extrapolation_from_charm_UP_ttgamma_nominal")


#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_bTagSF_DL1r_77_extrapolation_from_charm_DOWN_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_bTagSF_DL1r_77_extrapolation_from_charm_DOWN_ttgamma_nominal")






    draw_migration_matrix(obs, migration_matrix, "Results_Step5_NLO_prod_ver11_ljets_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index8/"+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)
#    draw_migration_matrix(obs, migration_matrix, "Results_Step5_NLO_prod_ver11_ljets_jvt_DOWN/"+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)
#    draw_migration_matrix(obs, migration_matrix, "Results_Step5_NLO_prod_ver11_ljets/"+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name) 
#    draw_migration_matrix(obs, migration_matrix, "Results_Step5_NLO_prod_ver11_non_zero_mig_ljets/"+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)
    draw_eff_plots(train_reco, train_truth, migration_matrix, obs, unfold_level)

def draw_eff_plots(nominal, truth, migration, obs, level):

    """ function to draw efficiency and efficiency plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import os
    import sys

    TH1D.SetDefaultSumw2()
    gROOT.SetBatch(True)
    dir_path = "Results_Step5_NLO_prod_ver11_ljets_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index8"
#    dir_path = "Results_Step5_NLO_prod_ver11_ljets_jvt_DOWN"
#    dir_path = "Results_Step5_NLO_prod_ver11_ljets"
#    dir_path = "Results_Step5_NLO_prod_ver11_non_zero_mig_ljets"
    if obs.name == "ph_pt":
	hist_name = "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
#	hist_name = "dR_ph_lep"
       hist_name = "ph_dRly"
    if obs.name == "dPhi_lep":
	hist_name = "event_dphill"
    if obs.name == "dEta_lep":
	hist_name = "event_detall"

    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.05)
    AtlasStyle.SetPadBottomMargin( 0.2)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()

    projectionX = migration.ProjectionX()  #Npart_reco
    projectionXnew = nominal.Clone()
    for bin_x in range(1, projectionX.GetNbinsX()+1):
        if not(projectionX.GetBinContent(bin_x) ==0):
            projectionXnew.SetBinContent(bin_x, projectionX.GetBinContent(bin_x))
            projectionXnew.SetBinError(bin_x, projectionX.GetBinError(bin_x))

    oneMinusfout = projectionXnew.Clone("oneMinusfout")
    oneMinusfout.Divide(nominal)  #nominal is Nreco
    SetOwnership(oneMinusfout,0)

    #projectionY = nominal.Clone()
    projectionY = migration.ProjectionY() # on the Yaxis truth 
#    projectionY = migration.ProjectionX() 
    projectionYnew = truth.Clone()
    for bin_y in range(1, projectionY.GetNbinsX()+1):
        if not(projectionY.GetBinContent(bin_y) ==0):
            projectionYnew.SetBinContent(bin_y, projectionY.GetBinContent(bin_y))
            projectionYnew.SetBinError(bin_y, projectionY.GetBinError(bin_y))
	    print ("projection Y error", projectionY.GetBinError(bin_y),  " bin value", projectionY.GetBinContent(bin_y) )
    print ("=======================")
    for bin_xx in range(1, truth.GetNbinsX()+1):
	print ("truth error", truth.GetBinError(bin_xx),  " bin value", truth.GetBinContent(bin_xx) )
    efficiency = projectionYnew.Clone("efficiency")
    efficiency.Divide(truth)
    SetOwnership(efficiency,0)
    print ("=======================")
    new_efficiency = TH1D()
    new_efficiency = TH1D(efficiency.GetName() + "_new", ";" + efficiency.GetXaxis().GetTitle() + ";" + efficiency.GetXaxis().GetTitle(),\
                      efficiency.GetNbinsX(), 0., efficiency.GetNbinsX())
    for bin_x in range(1, efficiency.GetNbinsX()+1):
        new_efficiency.SetBinContent(bin_x, efficiency.GetBinContent(bin_x))
        new_efficiency.SetBinError(bin_x, efficiency.GetBinError(bin_x))
	print ("efficiency error", efficiency.GetBinError(bin_x),  " bin value", efficiency.GetBinContent(bin_x) )
    

    new_oneMinusfout = TH1D()
    new_oneMinusfout = TH1D(oneMinusfout.GetName() + "_new", ";" + oneMinusfout.GetXaxis().GetTitle() + ";" + oneMinusfout.GetXaxis().GetTitle(),\
                      oneMinusfout.GetNbinsX(), 0., oneMinusfout.GetNbinsX())
    for bin_x in range(1, oneMinusfout.GetNbinsX()+1):
        new_oneMinusfout.SetBinContent(bin_x, oneMinusfout.GetBinContent(bin_x))
        new_oneMinusfout.SetBinError(bin_x, oneMinusfout.GetBinError(bin_x))
 
#    c1 = TCanvas()
    c1 = TCanvas("c","c", 0, 0, 600, 600)
    c1.SetLeftMargin(0.14)
    
    new_efficiency.GetXaxis().SetLabelSize(0.04)
    new_efficiency.GetYaxis().SetLabelSize(0.04)
    new_efficiency.GetXaxis().SetTitleOffset(1.25)
    new_efficiency.GetYaxis().SetTitleOffset(1.3)
    new_efficiency.GetYaxis().SetTitle("Correction")
    new_efficiency.GetYaxis().SetTitleSize(0.04)
    new_efficiency.GetXaxis().SetTitleSize(0.04)
    new_efficiency.GetXaxis().SetTitle(obs.latex_name_axis)
    new_efficiency.SetLineWidth(3)
    new_efficiency.SetLineColor(9)
    new_efficiency.SetMarkerColor(9)
    new_efficiency.SetMarkerSize(2)
    new_efficiency.SetMarkerStyle(22)
    new_efficiency.GetYaxis().SetRangeUser(0,1.5)
    for bin_x in range(1, truth.GetNbinsX()+1):
        new_efficiency.GetXaxis().SetBinLabel(bin_x, "")
    new_efficiency.Draw()

    new_efficiency.Draw("PE HIST SAME")

    new_oneMinusfout.SetLineWidth(3)
    new_oneMinusfout.SetLineColor(30)
    new_oneMinusfout.SetMarkerColor(30)
    new_oneMinusfout.SetMarkerSize(2)
    new_oneMinusfout.SetMarkerStyle(23)
    new_oneMinusfout.Draw("PE HIST SAME")

#    al.make_ATLAS_label(  0.17, 0.88,  1, c1, 0.04, "Simulation Internal", 3.2)        
    al.make_ATLAS_label(  0.17, 0.88,  1, c1, 0.04, "Simulation Preliminary", 3.2)        
    al.make_ATLAS_string( 0.17, 0.83, al.CME_STRING, 0.04)    
    if channel == "sinlepton":
    	text_box = "Single lepton"
    else:
    	text_box = "ljets"
    al.make_ATLAS_string( 0.17, 0.78, text_box, 0.04)    

    legend = TLegend(0.17, 0.69, 0.8, 0.75)
    legend.SetFillColor(0)
    legend.SetLineColor(0)
    legend.SetTextSize(0.04)
    legend.SetNColumns(2)
    legend.SetTextFont(42)
    legend.AddEntry(new_oneMinusfout,   "1 - f_{out}",           "LP")
    legend.AddEntry(new_efficiency, "Efficiency",           "LP")
    legend.Draw("same")

    t = TText();
    t.SetTextSize(0.03);
    t.SetTextAlign(22);
    y_pos = -0.05
    #This block to re-werite all bins' lower edge
    for bin_x in range(1, efficiency.GetNbinsX()+1):
	new_label = ""
        if "pt" in hist_name: ### We don't usually want the trailing .0 for integer bin labels ###
            new_label =  str(int(efficiency.GetXaxis().GetBinLowEdge(bin_x)))
        elif "dphi" in hist_name: ### We don't usually want the trailing .0 for integer bin labels ###
            new_label =  str(round(efficiency.GetXaxis().GetBinLowEdge(bin_x),2))
        else:
	    new_label =  str(round(efficiency.GetXaxis().GetBinLowEdge(bin_x),1))
	if (efficiency.GetXaxis().GetBinLowEdge(bin_x) == 0):
	    new_label = "0"
	if ((efficiency.GetXaxis().GetBinLowEdge(bin_x)*10)%10 == 0):
	    new_label =  str(int(efficiency.GetXaxis().GetBinLowEdge(bin_x)))
	t.DrawText(new_efficiency.GetXaxis().GetBinLowEdge(bin_x),y_pos, new_label);

        #This block to re-write last bin higher edge
	if (bin_x == efficiency.GetNbinsX()):
	    new_label2 = ""
	    if "pt" in hist_name: ### We don't usually want the trailing .0 for integer bin labels ###
                new_label2 =  str(int(efficiency.GetXaxis().GetBinLowEdge(bin_x)+efficiency.GetXaxis().GetBinWidth(bin_x)))
            elif "dphi" in hist_name: ### We don't usually want the trailing .0 for integer bin labels ###
                new_label2 =  str(round(efficiency.GetXaxis().GetBinLowEdge(bin_x)+efficiency.GetXaxis().GetBinWidth(bin_x),2))
            else:
	        new_label2 =  str(round(efficiency.GetXaxis().GetBinLowEdge(bin_x)+efficiency.GetXaxis().GetBinWidth(bin_x),1))
	    if (((efficiency.GetXaxis().GetBinLowEdge(bin_x)+efficiency.GetXaxis().GetBinWidth(bin_x))*10)%10 == 0):
		new_label2 =  str(int(efficiency.GetXaxis().GetBinLowEdge(bin_x)+efficiency.GetXaxis().GetBinWidth(bin_x)))
	    t.DrawText(new_efficiency.GetXaxis().GetBinLowEdge(bin_x)+new_efficiency.GetXaxis().GetBinWidth(bin_x),y_pos, new_label2);


    proYnew = truth.Clone()
#    new_mig = TH2D()
    for bin_x in range(1, migration.GetNbinsX()+1):
        for bin_y in range(1, migration.GetNbinsY()+1):
            binvalue = migration.GetBinContent(bin_x, bin_y)
#            print ("bin content new matrix is ###########", binvalue)
    new_mig = migration.Clone()
    print ("========================================")
    binvalue = 0
    binerror = 0 
    for bin_x in range(1, migration.GetNbinsX()+1):
        for bin_y in range(1, migration.GetNbinsY()+1):
            binvalue = migration.GetBinContent(bin_x, bin_y)
	    binerror = migration.GetBinError(bin_x, bin_y) 
	    #if (binvalue < 0):
	    #	#binvalue =   1e-06
 	    #	#binerror =  1e-06
            new_mig.SetBinContent(bin_x, bin_y, binvalue)
	    new_mig.SetBinError(bin_x, bin_y, binerror)
#	    print ("bin content new matrix is ###########", binvalue)
    eff_fout = TFile("Results_Step5_NLO_prod_ver11_ljets_weighted_bTagSF_DL1r_77_eigenvars_B_UP_index8" + str(obs.name) + ".root","RECREATE");
#    eff_fout = TFile("Results_Step5_NLO_prod_ver11_ljets" + str(obs.name) + ".root","RECREATE");
#    eff_fout = TFile("Results_Step5_NLO_prod_ver11_non_zero_mig_ljets" + str(obs.name) + ".root","RECREATE");
#    eff_fout = TFile("Results_Step5_NLO_prod_ver11_ljets_jvt_DOWN" + str(obs.name) + ".root","RECREATE");
#    eff_fout = TFile("eff_fout.root" ,"RECREATE")
    eff_fout.cd()
    proYnew.Write("truth_distribution")
#    migration.Write("mig_matr")
    new_mig.Write("mig_matr")
    new_efficiency.Write("efficiency")
    new_oneMinusfout.Write("oneMinusfout")
    gROOT.cd()
    eff_fout.Close()



    if channel == "sinlepton":
	chan_name = "ljets"
    if channel == "dilepton":
	chan_name = "ll"
    c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".pdf")
#    c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".eps")
#    c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".png")
    c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".C")

def draw_migration_matrix(obs, matrix, name, maximum=1.0):

    """ Function to draw a migration matrix 

    matrix : any 2D histogram
    name: output string for pdf/eps file
    maximum: Maximum z-axis value (shouldn't be more than 1)
    double_line_point: if it's a double differential response matrix, draw lines every n bins

    """

    from ROOT import TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership
    import math

    ###-- Configure the style to account for the z-axis labels --###
    gROOT.SetBatch(True)
    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.15)
    AtlasStyle.SetPadBottomMargin( 0.2)
    AtlasStyle.SetPadLeftMargin(   0.15)
    AtlasStyle.SetPaintTextFormat(".3f")
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()
    if "parton" in name:
        al.set_palette("blue",99)
    else:
        al.set_palette("green",99)
    
#    c1 = TCanvas()
    c1 = TCanvas("c1","c1", 0, 0, 600, 600)
    
    new_matrix = TH2D()
    new_matrix = TH2D(matrix.GetName() + "_new", ";" + matrix.GetXaxis().GetTitle() + ";" + matrix.GetYaxis().GetTitle(),\
                      matrix.GetNbinsX(), 0., matrix.GetNbinsX(),\
                      matrix.GetNbinsY(), 0., matrix.GetNbinsY())

    for bin_x in range(1, matrix.GetNbinsX()+1):
        new_matrix.GetXaxis().SetBinLabel(bin_x, "")
        for bin_y in range(1, matrix.GetNbinsY()+1):
	    bincontent = matrix.GetBinContent(bin_x, bin_y)
	    if (math.fabs(bincontent) < 0.01):
		bincontent = 0
            new_matrix.SetBinContent(bin_x, bin_y, bincontent)
            new_matrix.GetYaxis().SetBinLabel(bin_y, "")

        content= 0
    for bin_y in range(1, matrix.GetNbinsY()+1):
	norm = 0
        for bin_x in range(1, matrix.GetNbinsX()+1):
            norm += new_matrix.GetBinContent(bin_x, bin_y)
        for bin_x in range(1, matrix.GetNbinsX()+1):
#            new_matrix.SetBinContent(bin_x, bin_y, new_matrix.GetBinContent(bin_x, bin_y)/norm)
 	    content=new_matrix.GetBinContent(bin_x, bin_y)/norm
            if (math.fabs(content) < 0.01):
                content = 0
                new_matrix.SetBinContent(bin_x, bin_y, content)
	    new_matrix.SetBinContent(bin_x, bin_y, new_matrix.GetBinContent(bin_x, bin_y)/norm)
#            print ("matrix value ######## ", content )

    new_matrix.GetXaxis().SetTitle(obs.reco_axis_name)
    new_matrix.GetYaxis().SetTitle(obs.particle_axis_name)   
    new_matrix.GetXaxis().SetTitleSize(0.04)
    new_matrix.GetYaxis().SetTitleSize(0.04)
    new_matrix.GetXaxis().SetLabelSize(0.04)
    new_matrix.GetYaxis().SetLabelSize(0.04)
    new_matrix.GetXaxis().SetTitleOffset(1.2)
    new_matrix.GetYaxis().SetTitleOffset(1.5)
    if "parton" in name:
        new_matrix.GetYaxis().SetTitle(obs.parton_axis_name)
    new_matrix.SetMaximum(maximum)
    new_matrix.SetMinimum(0.0)
    new_matrix.SetMarkerSize(1.0); #  it was 1.5
    if matrix.GetNbinsX() < 13 and matrix.GetNbinsY() < 13:
        new_matrix.Draw("COLZ TEXT")
    else:
        new_matrix.Draw("COLZ")

    t = TText();
    t.SetTextSize(0.02); # 0.03 
    t.SetTextAlign(22);
    y_pos = -0.28
    for bin_x in range(1, matrix.GetNbinsX()+1):
	new_label = ""
        if "pt" in name: ### We don't usually want the trailing .0 for integer bin labels ###
            new_label =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)))
        elif "dphi" in name: ### We don't usually want the trailing .0 for integer bin labels ###
            new_label =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x),2))
        else:
	    new_label =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x),1))
	if (matrix.GetXaxis().GetBinLowEdge(bin_x) == 0):
	    new_label = "0"
	if ((matrix.GetXaxis().GetBinLowEdge(bin_x)*10)%10 == 0):
	    new_label =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)))
	t.DrawText(new_matrix.GetXaxis().GetBinLowEdge(bin_x),y_pos, new_label);

	if (bin_x == matrix.GetNbinsX()):
	    new_label2 = ""
	    if "pt" in name: ### We don't usually want the trailing .0 for integer bin labels ###
                new_label2 =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x)))
            elif "dphi" in name: ### We don't usually want the trailing .0 for integer bin labels ###
                new_label2 =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x),2))
            else:
	        new_label2 =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x),1))
	    if (((matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x))*10)%10 == 0):
		new_label2 =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x)))
	    t.DrawText(new_matrix.GetXaxis().GetBinLowEdge(bin_x)+new_matrix.GetXaxis().GetBinWidth(bin_x),y_pos, new_label2);

    x_pos = -0.5
    if "dphi" in name:
	x_pos = -0.6
    for bin_x in range(1, matrix.GetNbinsX()+1):
	new_label = ""
        if "pt" in name: ### We don't usually want the trailing .0 for integer bin labels ###
            new_label =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)))
        elif "dphi" in name: ### We don't usually want the trailing .0 for integer bin labels ###
            new_label =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x),2))
        else:
	   new_label =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x),1))
	if (matrix.GetXaxis().GetBinLowEdge(bin_x) == 0):
	    new_label = "0"
	if ((matrix.GetXaxis().GetBinLowEdge(bin_x)*10)%10 == 0):
	    new_label =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)))
	t.DrawText(x_pos,new_matrix.GetXaxis().GetBinLowEdge(bin_x), new_label);

	if (bin_x == matrix.GetNbinsX()):
	    new_label2 = ""
	    if "pt" in name: ### We don't usually want the trailing .0 for integer bin labels ###
                new_label2 =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x)))
            elif "dphi" in name: ### We don't usually want the trailing .0 for integer bin labels ###
                new_label2 =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x),2))
            else:
	       new_label2 =  str(round(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x),1))
	    if (((matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x))*10)%10 == 0):
		new_label2 =  str(int(matrix.GetXaxis().GetBinLowEdge(bin_x)+matrix.GetXaxis().GetBinWidth(bin_x)))
	    t.DrawText(x_pos, new_matrix.GetXaxis().GetBinLowEdge(bin_x)+new_matrix.GetXaxis().GetBinWidth(bin_x), new_label2);


    al.make_ATLAS_label(  0.18, 0.88,  1, c1, 0.04, " Simulation Internal")        
    al.make_ATLAS_string( 0.18, 0.825, al.CME_STRING, 0.04)    
    if channel == "sinlepton":
    	text_box = "Single lepton"
    else:
    	text_box = "ljets"
    al.make_ATLAS_string( 0.18, 0.78, text_box, 0.04)    
    
    c1.Print(name+".pdf")
#    c1.Print(name+".png")
#    c1.Print(name+".eps")
    c1.Print(name+".C")

def get_bin_label2(name, axis, bin_x):

    """ Function to create an axis label in the form 'low edge / up edge'

    name: any input string that has a standard variable name (e.g. ttbar_pt)
    axis: pointer to TAxis object
    bin_: bin index

    """

    new_label = "Not Found"
    if "pt" in name: ### We don't usually want the trailing .0 for integer bin labels ###
        new_label =  str(int(axis.GetBinLowEdge(bin_x)))
    elif "dphi" in name: ### We don't usually want the trailing .0 for integer bin labels ###
        new_label =  str(round(axis.GetBinLowEdge(bin_x),2))
    else:
	new_label =  str(round(axis.GetBinLowEdge(bin_x),1))
    
    return new_label

def get_bin_label(name, axis, bin_x):

    """ Function to create an axis label in the form 'low edge / up edge'

    name: any input string that has a standard variable name (e.g. ttbar_pt)
    axis: pointer to TAxis object
    bin_: bin index

    """

    new_label = "Not Found"
    if "pt" in name: ### We don't usually want the trailing .0 for integer bin labels ###
        new_label =  "#splitline{" + str(int(axis.GetBinLowEdge(bin_x))) + "#minus}{" + str(int(axis.GetBinUpEdge(bin_x))) + "}"
    elif "dphi" in name: ### We don't usually want the trailing .0 for integer bin labels ###
        new_label =  "#splitline{" + str(round(axis.GetBinLowEdge(bin_x),2)) + "#minus}{" + str(round(axis.GetBinUpEdge(bin_x),2)) + "}"
    else:
	new_label = "#splitline{" + str(round(axis.GetBinLowEdge(bin_x),1)) + "#minus}{" + str(round(axis.GetBinUpEdge(bin_x),1)) + "}"
    
    return new_label

###-- Piece of steering code that actually runs the unfolding --###
for obs in observables:
     hist_name = obs.name
     if obs.name == "dR_lep_ph": hist_name = "dR_lept"
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtB_n1/PL1_CtB_n1_full_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtB_P1/PL1_CtB_p1_full_ttgamma_nominal.root", "READ")

#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtW_n1/PL1_CtW_n1_full_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtW_p1/PL1_CtW_p1_full_ttgamma_nominal.root", "READ")

#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtG_n1/PL1_CtG_n1_full_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtG_p1/PL1_CtG_p1_full_ttgamma_nominal.root", "READ")


#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/EFT_SM/PL1_EFT_SM_MC16_full_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/WZ_CtB_n1/PL1_CtB_n1_WZetcone_mc16ade_ttgamma_nominal.root", "READ")

#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/CtB_0_CtG_n1_CtW_0/unfoldinputs/EFT_SM/PL7_mc16ede_EFT_SM_ttgamma_nominal.root","READ")
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/CtB_0_CtG_p1_CtW_0/unfoldinputs/NLO_prod/PL7_mc16aed_NLO_prod_mc16ade_ttgamma_nominal.root","READ")


#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/EFT_SM/PL1_SM_EFT_ejets_correct_raw_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/NLO_prod/PL1_NLO_prod_ejets_correct_raw_ttgamma_nominal.root", "READ")

#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/EFT_SM/PL1_SMEFT_ejets_correct_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/NLO_prod/PL1_NLO_prod_ejets_correct_ttgamma_nominal.root", "READ")


#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/EFT_SM/PL1_SMEFT_cuts_check_MC16aed_unweighted_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/NLO_prod/PL1_NLO_prod_cuts_check_MC16aed_unweighted_ttgamma_nominal.root", "READ")

#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/EFT_SM/PL1_SMEFT_cuts_check_MC16aed_ttgamma_nominal.root", "READ")

#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/systematics/unfoldinputs/systematics_files/PL1_sys_ttgamma_nominal.root", "READ") # version10 

     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/unfoldinputs/build/ttgamma_NLO_prod_v11_latestttgamma_nominal.root","READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/unfoldinputs/fakeSF/ttgamma_NLO_prod_v11_latestttgamma_nominal.root","READ") # Including OverFlow_Undeflow_pt
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/unfoldinputs/build/ttgamma_NLO_prod_v11ttgamma_nominal.root", "READ") # version11

#     unfolding_train_file  = TFile("/eos/home-b/bbatool/MUON_MS/unfoldinputs/build/MUON_MSttgamma_nominal.root","READ")

#     unfolding_train_file  = TFile("/eos/home-b/bbatool/JETs_Systematics/JET_EtaIntercalibration/JET_EtaIntercalibration_TotalStat/unfoldinputs/build/JET_EtaIntercalibration_TotalStatttgamma_nominal.root", "READ")




#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/CtB_0_CtG_n1_CtW_0/unfoldinputs/build/PL7_mc16ed_CtG_n1_mc16ade_ttgamma_nominal.root","READ")	
#     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/debugging/unfoldinputs/build/PL1_EFT_SMemu_mc16ade_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/debugging/unfoldinputs/NLO_prod/PL1_NLO_prod_emu_mc16ade_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/EFT_sample_plots/nominal/unfoldinputs/build/PL1_nominal_emu_mc16ade_ttgamma_nominal.root", "READ")
     if do_particle:
        doplot(obs, "particle")
     if do_parton:
        doplot(obs, "parton")

