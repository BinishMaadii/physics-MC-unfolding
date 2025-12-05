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
from ROOT import gRandom, gSystem, TH1, TH1D, TH1F, TH2D, TH2F, TLegend, TFile, TCanvas, TRandom3, SetOwnership, gROOT, TText
import json
import sys
import  cmath, math
from py_helper        import *
import atlas_labels_13 as al
import unfold_helper as uh
import unfold_config as config
from unfold_config import *
#import pdb
###-- Central information from the config files ---###
#files                 = files_13TeV_MC15_25ns
do_particle               = False
do_parton                 = False
do_pileup_UP	          = False
do_pileup_DOWN	          = False
do_photonSF_effIso_UP     = False
do_photonSF_effIso_DOWN   = False
do_photonSF_ID_UP         = False
do_photonSF_ID_DOWN         = False
do_jvt_UP 		    = False
do_jvt_DOWN 		    = False
do_leptonSF_EL_SF_Reco_UP   = False
do_leptonSF_EL_SF_Reco_DOWN = False
do_leptonSF_EL_SF_ID_UP     = False
do_leptonSF_EL_SF_ID_DOWN   = False
do_leptonSF_EL_SF_Trigger_UP = False
do_leptonSF_EL_SF_Trigger_DOWN = False
do_leptonSF_EL_SF_Isol_UP   = False
do_leptonSF_EL_SF_Isol_DOWN = False
do_muRUp 		    = False
do_muRDn 		    = False
do_muFUp		    = False
do_muFDn		    = False
do_bTagSF_DL1r_77_extrapolation_UP = False
do_bTagSF_DL1r_77_extrapolation_DOWN = False
do_bTagSF_DL1r_77_extrapolation_from_charm_UP  = False 
do_bTagSF_DL1r_77_extrapolation_from_charm_DOWN = False
do_JET_Highpt_down = False
do_JET_Highpt_up = False
do_PunchThrough_MC16_up = False
do_PunchThrough_MC16_down = False 
do_Pileup_RhoTopology_down = False
do_Pileup_RhoTopology_up = False 
do_Pileup_PtTerm_up = False
do_Pileup_PtTerm_down = False
do_Pileup_OffsetNPV_up = False
do_Pileup_OffsetNPV_down = False 
do_JET_Pileup_OffsetMu_up = False
do_JET_Pileup_OffsetMu_down = False
do_MUON_SAGITTA_RHO_up = False
do_MUON_SAGITTA_RHO_down = False
do_MUON_SCALE_up = False
do_MUON_SCALE_down = False
do_MUON_SAGITTA_RESBIAS_up = False
do_MUON_SAGITTA_RESBIAS_down = False
do_MUON_MS_up = False
do_MUON_MS_down = False
do_MUON_ID_up = False
do_MUON_ID_down = False
do_MET_SoftTrk_ResoPara = False
do_MET_SoftTrk_Scale_up = False
do_MET_SoftTrk_Scale_down = False
do_MET_SoftTrk_ResoParp = False 
do_EG_SCALE_ALL_up = False 
do_EG_SCALE_ALL_down = False
do_EG_SCALE_AF2_up = False
do_EG_SCALE_AF2_down = False 
do_EG_RESOLUTION_ALL_up = False 
do_EG_RESOLUTION_ALL_down = False 
do_JET_Flavor_Response_up = False 
do_JET_Flavor_Response_down = False
do_JET_Flavor_Composition_up = False
do_JET_Flavor_Composition_down = False
do_JET_BJES_Response_up = False
do_JET_BJES_Response_down = False 
do_JET_EtaIntercalibration_TotalStat_up = False
do_JET_EtaIntercalibration_TotalStat_down = False
do_JET_EtaIntercalibration_NonClosure_posEta_up = False
do_JET_EtaIntercalibration_NonClosure_posEta_down = False 
do_JET_EtaIntercalibration_NonClosure_negEta_up =  False 
do_JET_EtaIntercalibration_NonClosure_negEta_down = False 
do_JET_EtaIntercalibration_NonClosure_highE_up = False 
do_JET_EtaIntercalibration_NonClosure_highE_down = False 
do_JET_EtaIntercalibration_NonClosure_2018data_up = False
do_JET_EtaIntercalibration_NonClosure_2018data_down = False 
do_JET_EtaIntercalibration_Modelling_up = False
do_JET_EtaIntercalibration_Modelling_down = False 
do_JET_EffectiveNP_Statistical1_up =  False 
do_JET_EffectiveNP_Statistical1_down = False
do_JET_EffectiveNP_Statistical2_up =  False
do_JET_EffectiveNP_Statistical2_down = False
do_JET_EffectiveNP_Statistical3_up =  False
do_JET_EffectiveNP_Statistical3_down = False
do_JET_EffectiveNP_Statistical4_up =  False
do_JET_EffectiveNP_Statistical4_down = False
do_JET_EffectiveNP_Statistical5_up =  False
do_JET_EffectiveNP_Statistical5_down = False
do_JET_EffectiveNP_Statistical6_up =  False
do_JET_EffectiveNP_Statistical6_down = False
do_JET_EffectiveNP_Detector1_up = False 
do_JET_EffectiveNP_Detector1_down = False 
do_JET_EffectiveNP_Detector2_up = False
do_JET_EffectiveNP_Detector2_down = False
do_JET_EffectiveNP_Modelling1_up = False
do_JET_EffectiveNP_Modelling1_down = False
do_JET_EffectiveNP_Modelling2_up = False
do_JET_EffectiveNP_Modelling2_down = False
do_JET_EffectiveNP_Modelling3_up = False
do_JET_EffectiveNP_Modelling3_down = False
do_JET_EffectiveNP_Modelling4_up = False
do_JET_EffectiveNP_Modelling4_down = False
do_JET_JER_DataVsMC_MC16_up = False
do_JET_JER_DataVsMC_MC16_down = False
do_JET_EffectiveNP_Mixed1_up = False
do_JET_EffectiveNP_Mixed1_down = False
do_JET_EffectiveNP_Mixed2_up = False
do_JET_EffectiveNP_Mixed2_down = False
do_JET_EffectiveNP_Mixed3_up = False
do_JET_EffectiveNP_Mixed3_down = False 
do_EffectiveNP_1_up = False
do_EffectiveNP_1_down = False
do_EffectiveNP_2_up = False
do_EffectiveNP_2_down = False
do_EffectiveNP_3_up = False
do_EffectiveNP_3_down = False
do_EffectiveNP_4_up = False
do_EffectiveNP_4_down = False
do_EffectiveNP_5_up = False
do_EffectiveNP_5_down = False
do_EffectiveNP_6_up = False
do_EffectiveNP_6_down = False
do_EffectiveNP_7restTerm_up = False
do_EffectiveNP_7restTerm_down = False 
do_ttgamma_radiation_up =  False
do_ttgamma_radiation_down  =  False
do_ttgamma_var3_up =  False
do_ttgamma_var3_down  =  False
do_ttgamma_AFII  =  False
do_ttgamma_Herwig7  =  False
do_ttgamma_Herwig7_nonTruthljets  =  False
do_ttbar_hdamp_var = False

tag_JET_JER_DataVsMC_MC16_up= False
tag_JET_JER_DataVsMC_MC16_down = False
tag_JET_EffectiveNP_Mixed1_up = False
tag_JET_EffectiveNP_Mixed1_down = False
tag_JET_EffectiveNP_Mixed2_up = False
tag_JET_EffectiveNP_Mixed2_down = False
tag_JET_EffectiveNP_Mixed3_up = False
tag_JET_EffectiveNP_Mixed3_down = False
tag_EffectiveNP_1_up = False
tag_EffectiveNP_1_down = False
tag_EffectiveNP_2_up = False
tag_EffectiveNP_2_down = False
tag_EffectiveNP_3_up = False
tag_EffectiveNP_3_down = False
tag_EffectiveNP_4_up = False
tag_EffectiveNP_4_down = False
tag_EffectiveNP_5_up = False
tag_EffectiveNP_5_down = False
tag_EffectiveNP_6_up = False
tag_EffectiveNP_6_down = False
tag_EffectiveNP_7restTerm_up = False
tag_EffectiveNP_7restTerm_down = False
tag_JET_EtaIntercalibration_NonClosure_posEta_up = False
tag_JET_EtaIntercalibration_NonClosure_posEta_down = False
tag_JET_EtaIntercalibration_NonClosure_negEta_up =  False
tag_JET_EtaIntercalibration_NonClosure_negEta_down = False
tag_JET_EtaIntercalibration_NonClosure_highE_up = False
tag_JET_EtaIntercalibration_NonClosure_highE_down = False
tag_JET_EtaIntercalibration_NonClosure_2018data_up = False
tag_JET_EtaIntercalibration_NonClosure_2018data_down = False
tag_JET_EtaIntercalibration_Modelling_up = False
tag_JET_EtaIntercalibration_Modelling_down = False
tag_JET_EffectiveNP_Statistical1_up =  False
tag_JET_EffectiveNP_Statistical1_down = False
tag_JET_EffectiveNP_Statistical2_up =  False
tag_JET_EffectiveNP_Statistical2_down = False
tag_JET_EffectiveNP_Statistical3_up =  False
tag_JET_EffectiveNP_Statistical3_down = False
tag_JET_EffectiveNP_Statistical4_up =  False
tag_JET_EffectiveNP_Statistical4_down = False
tag_JET_EffectiveNP_Statistical5_up =  False
tag_JET_EffectiveNP_Statistical5_down = False
tag_JET_EffectiveNP_Statistical6_up =  False
tag_JET_EffectiveNP_Statistical6_down = False
tag_JET_EffectiveNP_Detector1_up = False
tag_JET_EffectiveNP_Detector1_down = False
tag_JET_EffectiveNP_Detector2_up = False
tag_JET_EffectiveNP_Detector2_down = False
tag_JET_EffectiveNP_Modelling1_up = False
tag_JET_EffectiveNP_Modelling1_down = False
tag_JET_EffectiveNP_Modelling2_up = False
tag_JET_EffectiveNP_Modelling2_down = False
tag_JET_EffectiveNP_Modelling3_up = False
tag_JET_EffectiveNP_Modelling3_down = False
tag_JET_EffectiveNP_Modelling4_up = False
tag_JET_EffectiveNP_Modelling4_down = False
tag_JET_Highpt_down = False
tag_JET_Highpt_up = False
tag_PunchThrough_MC16_up = False
tag_PunchThrough_MC16_down = False
tag_Pileup_RhoTopology_down = False
tag_Pileup_RhoTopology_up = False
tag_Pileup_PtTerm_up = False
tag_Pileup_PtTerm_down = False
tag_Pileup_OffsetNPV_up = False
tag_Pileup_OffsetNPV_down = False
tag_JET_Pileup_OffsetMu_up = False
tag_JET_Pileup_OffsetMu_down = False
tag_MUON_SAGITTA_RHO_up = False
tag_MUON_SAGITTA_RHO_down = False
tag_MUON_SCALE_up = False
tag_MUON_SCALE_down = False
tag_MUON_SAGITTA_RESBIAS_up = False
tag_MUON_SAGITTA_RESBIAS_down = False
tag_MUON_MS_up = False
tag_MUON_MS_down = False
tag_MUON_ID_up = False
tag_MUON_ID_down = False
tag_MET_SoftTrk_ResoPara = False
tag_MET_SoftTrk_ResoParp = False
tag_EG_SCALE_ALL_up = False
tag_EG_SCALE_ALL_down = False
tag_EG_SCALE_AF2_up = False
tag_EG_SCALE_AF2_down = False
tag_EG_RESOLUTION_ALL_up = False
tag_EG_RESOLUTION_ALL_down = False
tag_JET_Flavor_Response_up = False
tag_JET_Flavor_Response_down = False
tag_JET_Flavor_Composition_up = False
tag_JET_Flavor_Composition_down = False
tag_JET_BJES_Response_up = False
tag_JET_BJES_Response_down = False
tag_JET_EtaIntercalibration_TotalStat_up = False
tag_JET_EtaIntercalibration_TotalStat_down = False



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
if "do_pileup_UP" in str(arguments):
    print "Running Systematics"
    do_pileup_UP = True
if "do_pileup_DOWN" in str(arguments):
    print "Running Systematics"
    do_pileup_DOWN = True
if "do_photonSF_effIso_UP" in str(arguments):
    print "Running Systematics"
    do_photonSF_effIso_UP = True
if "do_photonSF_effIso_DOWN" in str(arguments):
    print "Running Systematics"
    do_photonSF_effIso_DOWN = True
if "do_photonSF_ID_UP" in str(arguments):
    print "generate_unfolding_input: Running Parton Level"
    do_photonSF_ID_UP = True
if "do_photonSF_ID_DOWN" in str(arguments):
    print "generate_unfolding_input: Running Parton Level"
    do_photonSF_ID_DOWN = True
if "do_jvt_UP" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_jvt_UP = True
if "do_jvt_DOWN" in str(arguments):
    print "Running Systematics"
    do_jvt_DOWN = True
if "do_leptonSF_EL_SF_Reco_UP" in str(arguments):
    print "Running Systematics"
    do_leptonSF_EL_SF_Reco_UP = True
if "do_leptonSF_EL_SF_Reco_DOWN" in str(arguments):
    print "Running Systematics"
    do_leptonSF_EL_SF_Reco_DOWN = True
if "do_leptonSF_EL_SF_ID_UP" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_leptonSF_EL_SF_ID_UP = True
if "do_leptonSF_EL_SF_ID_DOWN" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_leptonSF_EL_SF_ID_DOWN = True
if "do_leptonSF_EL_SF_Trigger_UP" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_leptonSF_EL_SF_Trigger_UP = True
if "do_leptonSF_EL_SF_Trigger_DOWN" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_leptonSF_EL_SF_Trigger_DOWN = True
if "do_leptonSF_EL_SF_Isol_UP" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_leptonSF_EL_SF_Isol_UP = True
if "do_leptonSF_EL_SF_Isol_DOWN" in str(arguments):
    print "generate_unfolding_input: Running Particle Level"
    do_leptonSF_EL_SF_Isol_DOWN = True
if "do_muRUp" in str(arguments):
    print "Running Systematics"
    do_muRUp = True
if "do_muRDn" in str(arguments):
    print "Running Systematics"
    do_muRDn = True
if "do_muFUp" in str(arguments):
    print "Running Systematics"
    do_muFUp = True
if "do_muFDn" in str(arguments):
    print "Running Systematics"
    do_muFDn = True 
if "do_bTagSF_DL1r_77_extrapolation_from_charm_UP" in str(arguments):
    print "Running Systematics"
    do_bTagSF_DL1r_77_extrapolation_from_charm_UP  = True
if "do_bTagSF_DL1r_77_extrapolation_from_charm_DOWN" in str(arguments):
    print "Running Systematics"
    do_bTagSF_DL1r_77_extrapolation_from_charm_DOWN  = True
if "do_bTagSF_DL1r_77_extrapolation_UP" in str(arguments):
    print "Running Systematics"
    do_bTagSF_DL1r_77_extrapolation_UP  = True
if "do_bTagSF_DL1r_77_extrapolation_DOWN" in str(arguments):
    print "Running Systematics"
    do_bTagSF_DL1r_77_extrapolation_DOWN  = True



if "do_JET_Highpt_down" in str(arguments):
    print "Running JET_Highpt_down"
    do_JET_Highpt_down = True
if "do_JET_Highpt_up" in str(arguments):
    print "Running JET_Highpt_up"
    do_JET_Highpt_up = True
if "do_PunchThrough_MC16_down" in str(arguments):
    print "Running PunchThrough_MC16_down"
    do_PunchThrough_MC16_down = True
if "do_PunchThrough_MC16_up" in str(arguments):
    print "Running PunchThrough_MC16_up"
    do_PunchThrough_MC16_up = True
if "do_Pileup_RhoTopology_down" in str(arguments):
    print "Running Pileup_RhoTopology down "
    do_Pileup_RhoTopology_down = True
if "do_Pileup_RhoTopology_up" in str(arguments):
    print "Running Pileup_RhoTopology up "
    do_Pileup_RhoTopology_up = True
if "do_Pileup_PtTerm_up" in str(arguments):
    print "Running do_Pileup_PtTerm_up "
    do_Pileup_PtTerm_up = True 
    tag_Pileup_PtTerm_up = True
if "do_Pileup_PtTerm_down" in str(arguments):
    print "Running do_Pileup_PtTerm_down "
    do_Pileup_PtTerm_down = True
    tag_Pileup_PtTerm_down = True
if "do_Pileup_OffsetNPV_up" in str(arguments):
    print "do_Pileup_OffsetNPV_up "
    do_Pileup_OffsetNPV_up  = True 
    tag_Pileup_OffsetNPV_up = True 
if "do_Pileup_OffsetNPV_down" in str(arguments):
    print "do_Pileup_OffsetNPV_down"
    do_Pileup_OffsetNPV_down  = True
    tag_Pileup_OffsetNPV_down = True
if "do_JET_Pileup_OffsetMu_up" in str(arguments):
    print "do_JET_Pileup_OffsetMu_up" 
    do_JET_Pileup_OffsetMu_up  = True 
    tag_JET_Pileup_OffsetMu_up = True 
if "do_JET_Pileup_OffsetMu_down" in str(arguments):
    print "do_JET_Pileup_OffsetMu_down"
    do_JET_Pileup_OffsetMu_down  = True
    tag_JET_Pileup_OffsetMu_down = True
if "do_MUON_SAGITTA_RHO_up" in str(arguments):
    print "do_MUON_SAGITTA_RHO_up" 
    do_MUON_SAGITTA_RHO_up = True 
    tag_MUON_SAGITTA_RHO_up = True 
if "do_MUON_SAGITTA_RHO_down" in str(arguments):
    print "do_MUON_SAGITTA_RHO_down"
    do_MUON_SAGITTA_RHO_down = True
    tag_MUON_SAGITTA_RHO_down = True
if "do_MUON_SCALE_up" in str(arguments):
    print "do_MUON_SCALE_up" 
    do_MUON_SCALE_up = True 
    tag_MUON_SCALE_up  = True 
if "do_MUON_SCALE_down" in str(arguments):
    print "do_MUON_SCALE_down"
    do_MUON_SCALE_down = True
    tag_MUON_SCALE_down  = True
if "do_MUON_SAGITTA_RESBIAS_up" in str(arguments):
    print "do_MUON_SAGITTA_RESBIAS_up" 
    do_MUON_SAGITTA_RESBIAS_up = True 
    tag_MUON_SAGITTA_RESBIAS_up = True 
if "do_MUON_SAGITTA_RESBIAS_down" in str(arguments):
    print "do_MUON_SAGITTA_RESBIAS_down"
    do_MUON_SAGITTA_RESBIAS_down = True
    tag_MUON_SAGITTA_RESBIAS_down = True
if "do_MUON_MS_up" in str(arguments):
    print "do_MUON_MS_up" 
    do_MUON_MS_up = True 
    tag_MUON_MS_up = True 
if "do_MUON_MS_down" in str(arguments):
    print "do_MUON_MS_down"
    do_MUON_MS_down = True
    tag_MUON_MS_down = True 
if "do_MUON_ID_up" in str(arguments):
    print "do_MUON_ID_up"
    do_MUON_ID_up = True
    tag_MUON_ID_up = True  
if "do_MUON_ID_down" in str(arguments):
    print "do_MUON_ID_down"
    do_MUON_ID_down = True
    tag_MUON_ID_down = True

if "do_MET_SoftTrk_ResoPara" in str(arguments):
    print "do_MET_SoftTrk_ResoPara running"
    do_MET_SoftTrk_ResoPara  = True 
    tag_MET_SoftTrk_ResoPara = True 
if "do_MET_SoftTrk_ResoParp" in str(arguments):
    print "do_MET_SoftTrk_ResoParp running"
    do_MET_SoftTrk_ResoParp  = True
    tag_MET_SoftTrk_ResoParp = True 

if "do_MET_SoftTrk_Scale_up" in str(arguments):
    print "do_MET_SoftTrk_Scale_up running"
    do_MET_SoftTrk_Scale_up  = True
    tag_MET_SoftTrk_Scale_up = True

if "do_MET_SoftTrk_Scale_down" in str(arguments):
    print "do_MET_SoftTrk_Scale_down running"
    do_MET_SoftTrk_Scale_down  = True
    tag_MET_SoftTrk_Scale_down = True

if "do_EG_SCALE_ALL_up" in str(arguments):
    print "do_EG_SCALE_ALL_up"
    do_EG_SCALE_ALL_up = True
    tag_EG_SCALE_ALL_up = True
if "do_EG_SCALE_ALL_down" in str(arguments):
    print "do_EG_SCALE_ALL_down"
    do_EG_SCALE_ALL_down = True
    tag_EG_SCALE_ALL_down = True
if "do_EG_SCALE_AF2_up" in str(arguments):
    print "do_EG_SCALE_AF2_up"
    do_EG_SCALE_AF2_up = True
    tag_EG_SCALE_AF2_up = True
if "do_EG_SCALE_AF2_down" in str(arguments):
    print "do_EG_SCALE_AF2_down"
    do_EG_SCALE_AF2_down = True
    tag_EG_SCALE_AF2_down = True
if "do_EG_RESOLUTION_ALL_up" in str(arguments):
    print "do_EG_RESOLUTION_ALL_up"
    do_EG_RESOLUTION_ALL_up = True
    tag_EG_RESOLUTION_ALL_up = True
if "do_EG_RESOLUTION_ALL_down" in str(arguments):
    print "do_EG_RESOLUTION_ALL_down"
    do_EG_RESOLUTION_ALL_down = True
    tag_EG_RESOLUTION_ALL_down = True
if "do_JET_Flavor_Response_up" in str(arguments):
    print "do_JET_Flavor_Response_up"
    do_JET_Flavor_Response_up = True
    tag_JET_Flavor_Response_up = True

if "do_JET_Flavor_Response_down" in str(arguments):
    print "do_JET_Flavor_Response_down"
    do_JET_Flavor_Response_down = True
    tag_JET_Flavor_Response_down = True
if "do_JET_Flavor_Composition_up" in str(arguments):
    print "do_JET_Flavor_Composition_up"
    do_JET_Flavor_Composition_up = True
    tag_JET_Flavor_Composition_up = True
if "do_JET_Flavor_Composition_down" in str(arguments):
    print "do_JET_Flavor_Composition_down"
    do_JET_Flavor_Composition_down = True
    tag_JET_Flavor_Composition_down = True
if "do_JET_BJES_Response_up" in str(arguments):
    print "do_JET_BJES_Response_up"
    do_JET_BJES_Response_up = True 
    tag_JET_BJES_Response_up = True 
if "do_JET_BJES_Response_down" in str(arguments):
    print "do_JET_BJES_Response_down"
    do_JET_BJES_Response_down = True 
    tag_JET_BJES_Response_down = True
if "do_JET_EtaIntercalibration_TotalStat_up" in str(arguments):
    print "do_JET_EtaIntercalibration_TotalStat_up"
    do_JET_EtaIntercalibration_TotalStat_up = True
if "do_JET_EtaIntercalibration_TotalStat_down" in str(arguments):
    print "do_JET_EtaIntercalibration_TotalStat_down"
    do_JET_EtaIntercalibration_TotalStat_down = True
if "do_JET_EtaIntercalibration_NonClosure_posEta_up" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_posEta_up"
    do_JET_EtaIntercalibration_NonClosure_posEta_up = True
if "do_JET_EtaIntercalibration_NonClosure_posEta_down" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_posEta_down"
    do_JET_EtaIntercalibration_NonClosure_posEta_down = True
if "do_JET_EtaIntercalibration_NonClosure_negEta_up" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_negEta_up"
    do_JET_EtaIntercalibration_NonClosure_negEta_up = True
if "do_JET_EtaIntercalibration_NonClosure_negEta_down" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_negEta_down"
    do_JET_EtaIntercalibration_NonClosure_negEta_down = True
if "do_JET_EtaIntercalibration_NonClosure_highE_up" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_highE_up"
    do_JET_EtaIntercalibration_NonClosure_highE_up = True
if "do_JET_EtaIntercalibration_NonClosure_highE_down" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_highE_down"
    do_JET_EtaIntercalibration_NonClosure_highE_down = True
if "do_JET_EtaIntercalibration_NonClosure_2018data_up" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_2018data_up"
    do_JET_EtaIntercalibration_NonClosure_2018data_up = True
if "do_JET_EtaIntercalibration_NonClosure_2018data_down" in str(arguments):
    print "do_JET_EtaIntercalibration_NonClosure_2018data_down"
    do_JET_EtaIntercalibration_NonClosure_2018data_down = True
if "do_JET_EtaIntercalibration_Modelling_up" in str(arguments):
    print "do_JET_EtaIntercalibration_Modelling_up"
    do_JET_EtaIntercalibration_Modelling_up = True
if "do_JET_EtaIntercalibration_Modelling_down" in str(arguments):
    print "do_JET_EtaIntercalibration_Modelling_down"
    do_JET_EtaIntercalibration_Modelling_down = True
if "do_JET_EffectiveNP_Statistical1_up" in str(arguments):
    print "do_JET_EffectiveNP_Statistical1_up"
    do_JET_EffectiveNP_Statistical1_up = True 
if "do_JET_EffectiveNP_Statistical1_down" in str(arguments):
    print "do_JET_EffectiveNP_Statistical1_down"
    do_JET_EffectiveNP_Statistical1_down = True 
if "do_JET_EffectiveNP_Statistical2_up" in str(arguments):
    print "do_JET_EffectiveNP_Statistical2_up"
    do_JET_EffectiveNP_Statistical2_up = True 
if "do_JET_EffectiveNP_Statistical2_down" in str(arguments):
    print "do_JET_EffectiveNP_Statistical2_down"
    do_JET_EffectiveNP_Statistical2_down = True 
if "do_JET_EffectiveNP_Statistical3_up" in str(arguments):
    print "do_JET_EffectiveNP_Statistical3_up"
    do_JET_EffectiveNP_Statistical3_up = True 
if "do_JET_EffectiveNP_Statistical3_down" in str(arguments):
    print "do_JET_EffectiveNP_Statistical3_down"
    do_JET_EffectiveNP_Statistical3_down = True 
if "do_JET_EffectiveNP_Statistical4_up" in str(arguments):
    print "do_JET_EffectiveNP_Statistical4_up"
    do_JET_EffectiveNP_Statistical4_up = True 
if "do_JET_EffectiveNP_Statistical4_down" in str(arguments):
    print "do_JET_EffectiveNP_Statistical4_down"
    do_JET_EffectiveNP_Statistical4_down = True 
if "do_JET_EffectiveNP_Statistical5_up" in str(arguments):
    print "do_JET_EffectiveNP_Statistical5_up"
    do_JET_EffectiveNP_Statistical5_up = True 
if "do_JET_EffectiveNP_Statistical5_down" in str(arguments):
    print "do_JET_EffectiveNP_Statistical5_down"
    do_JET_EffectiveNP_Statistical5_down = True 
if "do_JET_EffectiveNP_Statistical6_up" in str(arguments):
    print "do_JET_EffectiveNP_Statistical6_up"
    do_JET_EffectiveNP_Statistical6_up = True 
if  "do_JET_EffectiveNP_Statistical6_down" in str(arguments): 
    print "do_JET_EffectiveNP_Statistical6_down"
    do_JET_EffectiveNP_Statistical6_down = True 
if "do_JET_EffectiveNP_Modelling1_up" in str(arguments):
    print "do_JET_EffectiveNP_Modelling1_up"
    do_JET_EffectiveNP_Modelling1_up = True
if "do_JET_EffectiveNP_Modelling1_down" in str(arguments):
    print "do_JET_EffectiveNP_Modelling1_down"
    do_JET_EffectiveNP_Modelling1_down = True
if "do_JET_EffectiveNP_Modelling2_up" in str(arguments):
    print "do_JET_EffectiveNP_Modelling2_up"
    do_JET_EffectiveNP_Modelling2_up = True
if "do_JET_EffectiveNP_Modelling2_down" in str(arguments):
    print "do_JET_EffectiveNP_Modelling2_down"
    do_JET_EffectiveNP_Modelling2_down = True
if "do_JET_EffectiveNP_Modelling3_up" in str(arguments):
    print "do_JET_EffectiveNP_Modelling3_up"
    do_JET_EffectiveNP_Modelling3_up = True
if "do_JET_EffectiveNP_Modelling3_down" in str(arguments):
    print "do_JET_EffectiveNP_Modelling3_down"
    do_JET_EffectiveNP_Modelling3_down = True
if "do_JET_EffectiveNP_Modelling4_up" in str(arguments):
    print "do_JET_EffectiveNP_Modelling4_up"
    do_JET_EffectiveNP_Modelling4_up = True
if "do_JET_EffectiveNP_Modelling4_down" in str(arguments):
    print "do_JET_EffectiveNP_Modelling4_down"
    do_JET_EffectiveNP_Modelling4_down = True
if "do_JET_EffectiveNP_Detector1_up" in str(arguments):
    print "do_JET_EffectiveNP_Detector1_up"
    do_JET_EffectiveNP_Detector1_up = True
if "do_JET_EffectiveNP_Detector1_down" in str(arguments):
    print "do_JET_EffectiveNP_Detector1_down"
    do_JET_EffectiveNP_Detector1_down = True
if "do_JET_EffectiveNP_Detector2_up" in str(arguments):
    print "do_JET_EffectiveNP_Detector2_up"
    do_JET_EffectiveNP_Detector2_up = True
if "do_JET_EffectiveNP_Detector2_down" in str(arguments):
    print "do_JET_EffectiveNP_Detector2_down"
    do_JET_EffectiveNP_Detector2_down = True

if "do_JET_EffectiveNP_Mixed1_up" in str(arguments):
    print "do_JET_EffectiveNP_Mixed1_up"
    do_JET_EffectiveNP_Mixed1_up = True
if "do_JET_EffectiveNP_Mixed1_down" in str(arguments):
    print "do_JET_EffectiveNP_Mixed1_down"
    do_JET_EffectiveNP_Mixed1_down = True
if "do_JET_EffectiveNP_Mixed2_up" in str(arguments):
    print "do_JET_EffectiveNP_Mixed2_up"
    do_JET_EffectiveNP_Mixed2_up = True
if "do_JET_EffectiveNP_Mixed2_down" in str(arguments):
    print "do_JET_EffectiveNP_Mixed2_down"
    do_JET_EffectiveNP_Mixed2_down = True
if "do_JET_EffectiveNP_Mixed3_up" in str(arguments):
    print "do_JET_EffectiveNP_Mixed3_up"
    do_JET_EffectiveNP_Mixed3_up = True
if "do_JET_EffectiveNP_Mixed3_down" in str(arguments):
    print "do_JET_EffectiveNP_Mixed3_down"
    do_JET_EffectiveNP_Mixed3_down = True

if "do_JET_JER_DataVsMC_MC16_up" in str(arguments):
    print "JET_JER_DataVsMC_MC16" 
    do_JET_JER_DataVsMC_MC16_up = True

if "do_JET_JER_DataVsMC_MC16_down" in str(arguments):
    print "JET_JER_DataVsMC_MC16"
    do_JET_JER_DataVsMC_MC16_down = True

if "do_EffectiveNP_1_up" in str(arguments):
    print "do_EffectiveNP_1_up"
    do_EffectiveNP_1_up = True
if "do_EffectiveNP_1_down" in str(arguments):
    print "do_EffectiveNP_1_down"
    do_EffectiveNP_1_down = True
if "do_EffectiveNP_2_up" in str(arguments):
    print "do_EffectiveNP_2_up"
    do_EffectiveNP_2_up = True
if "do_EffectiveNP_2_down" in str(arguments):
    print "do_EffectiveNP_2_down"
    do_EffectiveNP_2_down = True
if "do_EffectiveNP_3_up" in str(arguments):
    print "do_EffectiveNP_3_up"
    do_EffectiveNP_3_up = True
if "do_EffectiveNP_3_down" in str(arguments):
    print "do_EffectiveNP_3_down"
    do_EffectiveNP_3_down = True
if "do_EffectiveNP_4_up" in str(arguments):
    print "do_EffectiveNP_4_up"
    do_EffectiveNP_4_up = True
if "do_EffectiveNP_4_down" in str(arguments):
    print "do_EffectiveNP_4_down"
    do_EffectiveNP_4_down = True
if "do_EffectiveNP_5_up" in str(arguments):
    print "do_EffectiveNP_5_up"
    do_EffectiveNP_5_up = True
if "do_EffectiveNP_5_down" in str(arguments):
    print "do_EffectiveNP_5_down"
    do_EffectiveNP_5_down = True
if "do_EffectiveNP_6_up" in str(arguments):
    print "do_EffectiveNP_6_up"
    do_EffectiveNP_6_up = True
if "do_EffectiveNP_6_down" in str(arguments):
    print "do_EffectiveNP_6_down"
    do_EffectiveNP_6_down = True

if "do_EffectiveNP_7restTerm_up" in str(arguments):
    print "do_EffectiveNP_7restTerm_up running"
    do_EffectiveNP_7restTerm_up = True
if "do_EffectiveNP_7restTerm_down" in str(arguments):
    print "do_EffectiveNP_7restTerm_down running"
    do_EffectiveNP_7restTerm_down = True

if "do_ttgamma_AFII" in str(arguments):
    print "ttgamma_radiation_AFII" 
    do_ttgamma_AFII  =  True

if "do_ttbar_hdamp_var" in str(arguments):
    print "ttbar_hdamp_var"
    do_ttbar_hdamp_var  =  True

if "do_ttgamma_Herwig7" in str(arguments):
    print "ttgamma_Herwig7 running" 
    do_ttgamma_Herwig7  =  True


if "do_ttgamma_Herwig7_nonTruthljets" in str(arguments):
    print "do_ttgamma_Herwig7_nonTruthljets"
    do_ttgamma_Herwig7_nonTruthljets = True

if "do_ttgamma_radiation_up"  in str(arguments):
    print "ttgamma_radiation_up running" 
    do_ttgamma_radiation_up  =  True

if "do_ttgamma_radiation_down" in str(arguments):
    print "ttgamma_radiation_down running"
    do_ttgamma_radiation_down  =  True  

if "do_ttgamma_var3_up"  in str(arguments):
    print "ttgamma_var3_up running"
    do_ttgamma_var3_up  =  True

if "do_ttgamma_var3_down" in str(arguments):
    print "ttgamma_var3_down running"
    do_ttgamma_var3_down  =  True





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
if (do_pileup_UP) :
    syst = "_pileup_UP_"
if (do_pileup_DOWN) :
    syst = "_pileup_DOWN_"
if (do_photonSF_effIso_UP) :
   syst = "_photonSF_effIso_UP_"
if (do_photonSF_effIso_DOWN) :
   syst = "_photonSF_effIso_DOWN_"
if (do_photonSF_ID_UP) :
   syst = "_photonSF_ID_UP_"
if (do_photonSF_ID_DOWN) :
   syst = "_photonSF_ID_DOWN_"
if (do_jvt_UP) :
   syst = "_jvt_UP_"
if (do_jvt_DOWN) :
   syst = "_jvt_DOWN_"
if (do_leptonSF_EL_SF_Reco_UP) :
   syst = "_leptonSF_EL_SF_Reco_UP_"
if (do_leptonSF_EL_SF_Reco_DOWN) :
   syst = "_leptonSF_EL_SF_Reco_DOWN_"
if (do_leptonSF_EL_SF_ID_UP) :
   syst = "_leptonSF_EL_SF_ID_UP_"
if (do_leptonSF_EL_SF_ID_DOWN) :
   syst = "_leptonSF_EL_SF_ID_DOWN_"
if (do_leptonSF_EL_SF_Trigger_UP) :
   syst = "_leptonSF_EL_SF_Trigger_UP_"
if (do_leptonSF_EL_SF_Trigger_DOWN) :
   syst = "_leptonSF_EL_SF_Trigger_DOWN_"
if (do_leptonSF_EL_SF_Isol_UP):
   syst = "_leptonSF_EL_SF_Isol_UP_"
if (do_leptonSF_EL_SF_Isol_DOWN):
   syst = "_leptonSF_EL_SF_Isol_DOWN_"
if (do_muRUp):
   syst = "_muRUp_"
if (do_muRDn):
   syst = "_muRDn_"
if (do_muFUp):
   syst = "_muFUp_"
if (do_muFDn):
   syst = "_muFDn_"
if (do_bTagSF_DL1r_77_extrapolation_UP):
   syst = "_bTagSF_DL1r_77_extrapolation_UP_"
if (do_bTagSF_DL1r_77_extrapolation_DOWN):
   syst = "_bTagSF_DL1r_77_extrapolation_DOWN_" 
if (do_bTagSF_DL1r_77_extrapolation_from_charm_DOWN):
   syst = "_bTagSF_DL1r_77_extrapolation_from_charm_DOWN_"
if (do_bTagSF_DL1r_77_extrapolation_from_charm_UP):
   syst = "_bTagSF_DL1r_77_extrapolation_from_charm_UP_" 
if (do_JET_Highpt_up or do_PunchThrough_MC16_up or do_Pileup_RhoTopology_up or do_Pileup_PtTerm_up or do_Pileup_OffsetNPV_up or do_JET_Pileup_OffsetMu_up or do_MUON_SAGITTA_RHO_up or do_MUON_SCALE_up  or do_MUON_SAGITTA_RESBIAS_up or do_MUON_MS_up or do_MUON_ID_up
 or do_MET_SoftTrk_ResoPara or do_MET_SoftTrk_ResoParp or do_MET_SoftTrk_Scale_up or do_EG_SCALE_ALL_up or  do_EG_SCALE_AF2_up or do_EG_RESOLUTION_ALL_up or do_JET_Flavor_Response_up or do_JET_Flavor_Composition_up
or do_JET_BJES_Response_up or do_JET_EtaIntercalibration_TotalStat_up or do_JET_EtaIntercalibration_NonClosure_posEta_up or do_JET_EtaIntercalibration_NonClosure_negEta_up or do_JET_EtaIntercalibration_NonClosure_highE_up or do_JET_EtaIntercalibration_NonClosure_2018data_up or do_JET_EtaIntercalibration_Modelling_up or do_JET_EffectiveNP_Statistical1_up or do_JET_EffectiveNP_Statistical2_up or do_JET_EffectiveNP_Statistical3_up or do_JET_EffectiveNP_Statistical4_up or do_JET_EffectiveNP_Statistical5_up or do_JET_EffectiveNP_Statistical6_up or  do_JET_EffectiveNP_Detector1_up or do_JET_EffectiveNP_Detector2_up or  do_JET_EffectiveNP_Modelling1_up or do_JET_EffectiveNP_Modelling2_up or do_JET_EffectiveNP_Modelling3_up or do_JET_EffectiveNP_Modelling4_up or do_JET_JER_DataVsMC_MC16_up or do_JET_EffectiveNP_Mixed1_up or do_JET_EffectiveNP_Mixed2_up or do_JET_EffectiveNP_Mixed3_up or do_EffectiveNP_1_up or do_EffectiveNP_2_up or do_EffectiveNP_3_up or do_EffectiveNP_3_up or do_EffectiveNP_4_up or do_EffectiveNP_5_up or do_EffectiveNP_6_up or do_EffectiveNP_7restTerm_up or do_ttgamma_radiation_up or do_ttgamma_var3_up  or do_ttgamma_AFII or do_ttbar_hdamp_var): 
   syst = "_UP"
   syst2 = "_up_"


if (do_JET_Highpt_down or do_PunchThrough_MC16_down or do_Pileup_RhoTopology_down or do_Pileup_PtTerm_down or do_Pileup_OffsetNPV_down or do_JET_Pileup_OffsetMu_down or do_MUON_SAGITTA_RHO_down or do_MUON_SCALE_down  or do_MUON_SAGITTA_RESBIAS_down or do_MUON_MS_down or do_MUON_ID_down
 or do_MET_SoftTrk_ResoPara or do_MET_SoftTrk_ResoParp or do_MET_SoftTrk_Scale_down or do_EG_SCALE_ALL_down or  do_EG_SCALE_AF2_down or do_EG_RESOLUTION_ALL_down or do_JET_Flavor_Response_down or do_JET_Flavor_Composition_down
or do_JET_BJES_Response_down or do_JET_EtaIntercalibration_TotalStat_down or do_JET_EtaIntercalibration_NonClosure_posEta_down or do_JET_EtaIntercalibration_NonClosure_negEta_down or do_JET_EtaIntercalibration_NonClosure_highE_down or do_JET_EtaIntercalibration_NonClosure_2018data_down or do_JET_EtaIntercalibration_Modelling_down or do_JET_EffectiveNP_Statistical1_down or do_JET_EffectiveNP_Statistical2_down or do_JET_EffectiveNP_Statistical3_down or do_JET_EffectiveNP_Statistical4_down or do_JET_EffectiveNP_Statistical5_down or do_JET_EffectiveNP_Statistical6_down or  do_JET_EffectiveNP_Detector1_down or do_JET_EffectiveNP_Detector2_down or  do_JET_EffectiveNP_Modelling1_down or do_JET_EffectiveNP_Modelling2_down or do_JET_EffectiveNP_Modelling3_down or do_JET_EffectiveNP_Modelling4_down or do_JET_JER_DataVsMC_MC16_down or do_JET_EffectiveNP_Mixed1_down or do_JET_EffectiveNP_Mixed2_down or do_JET_EffectiveNP_Mixed3_down or do_EffectiveNP_1_down or do_EffectiveNP_2_down or do_EffectiveNP_3_down or do_EffectiveNP_3_down or do_EffectiveNP_4_down or do_EffectiveNP_5_down or do_EffectiveNP_6_down or do_EffectiveNP_7restTerm_down or do_ttgamma_radiation_down  or do_ttgamma_Herwig7 or do_ttgamma_Herwig7_nonTruthljets or do_ttgamma_var3_down):
   syst = "_DOWN"
   syst2 = "_down_"


if (do_muRUp):
   tag = "_muRUp"
if (do_muRDn):
   tag = "_muRDn"
if (do_muFUp):
   tag = "_muFUp"
if (do_muFDn):
   tag = "_muFDn"


if (do_JET_Highpt_up) :
	tag = "_JET_SingleParticle_HighPt"
if (do_PunchThrough_MC16_up):
	tag =  "_JET_PunchThrough_MC16"
if (do_Pileup_RhoTopology_up):
	tag = "_JET_Pileup_RhoTopology"
if (do_Pileup_PtTerm_up):
	tag = "_JET_Pileup_PtTerm"
if (do_Pileup_OffsetNPV_up):
	tag = "_JET_Pileup_OffsetNPV"
if (do_JET_Pileup_OffsetMu_up):
	tag = "_JET_Pileup_OffsetMu"
if (do_MUON_SAGITTA_RHO_up):
	tag = "_MUON_SAGITTA_RHO"
if (do_MUON_SCALE_up):
	tag = "_MUON_SCALE"
if (do_MUON_SAGITTA_RESBIAS_up):
	tag = "_MUON_SAGITTA_RESBIAS"
if (do_MUON_MS_up):
	tag = "_MUON_MS"
if (do_MUON_ID_up):
	tag = "_MUON_ID"
if (do_EG_SCALE_ALL_up):
	tag = "_EG_SCALE_ALL"
if (do_EG_SCALE_AF2_up):
	tag = "_EG_SCALE_AF2"
if (do_EG_RESOLUTION_ALL_up):
	tag = "_EG_RESOLUTION_ALL"
if (do_JET_Flavor_Response_up):
	tag = "_JET_Flavor_Response"
if (do_MET_SoftTrk_ResoPara):
	tag = "_MET_SoftTrk_ResoPara"
if (do_MET_SoftTrk_ResoParp):
	tag = "_MET_SoftTrk_ResoParp"
if (do_MET_SoftTrk_Scale_up):
        tag = "_MET_SoftTrk_Scale"
if (do_JET_Flavor_Composition_up):
	tag = "_JET_Flavor_Composition"
if (do_JET_BJES_Response_up):
	tag = "_JET_BJES_Response"
if (do_JET_EtaIntercalibration_TotalStat_up):
	tag = "_JET_EtaIntercalibration_TotalStat"
if (do_JET_EtaIntercalibration_NonClosure_posEta_up):
	tag = "_JET_EtaIntercalibration_NonClosure_posEta"
if (do_JET_EtaIntercalibration_NonClosure_negEta_up):
	tag = "_JET_EtaIntercalibration_NonClosure_negEta"
if (do_JET_EtaIntercalibration_NonClosure_highE_up):
	tag = "_JET_EtaIntercalibration_NonClosure_highE"
if (do_JET_EtaIntercalibration_NonClosure_2018data_up):
	tag = "_JET_EtaIntercalibration_NonClosure_2018data"
if (do_JET_EtaIntercalibration_Modelling_up):
	tag = "_JET_EtaIntercalibration_Modelling"
if (do_JET_EffectiveNP_Statistical1_up):
	tag = "_JET_EffectiveNP_Statistical1"
if (do_JET_EffectiveNP_Statistical2_up):
	tag = "_JET_EffectiveNP_Statistical2"
if (do_JET_EffectiveNP_Statistical3_up):
	tag = "_JET_EffectiveNP_Statistical3"
if (do_JET_EffectiveNP_Statistical4_up):
	tag = "_JET_EffectiveNP_Statistical4"
if (do_JET_EffectiveNP_Statistical5_up):
        tag = "_JET_EffectiveNP_Statistical5"
if (do_JET_EffectiveNP_Statistical6_up):
        tag = "_JET_EffectiveNP_Statistical6"
if (do_JET_EffectiveNP_Detector1_up):
        tag = "_JET_EffectiveNP_Detector1"
if (do_JET_EffectiveNP_Detector2_up):
        tag = "_JET_EffectiveNP_Detector2"
if (do_JET_EffectiveNP_Modelling1_up):
        tag = "_JET_EffectiveNP_Modelling1"
if (do_JET_EffectiveNP_Modelling2_up):
        tag = "_JET_EffectiveNP_Modelling2"
if (do_JET_EffectiveNP_Modelling3_up):
        tag = "_JET_EffectiveNP_Modelling3"
if (do_JET_EffectiveNP_Modelling4_up):
        tag = "_JET_EffectiveNP_Modelling4"
if (do_JET_EffectiveNP_Mixed1_up):
        tag = "_JET_EffectiveNP_Mixed1"
if (do_JET_EffectiveNP_Mixed2_up):
        tag = "_JET_EffectiveNP_Mixed2"
if (do_JET_EffectiveNP_Mixed3_up):
        tag = "_JET_EffectiveNP_Mixed3"
if (do_EffectiveNP_1_up):
        tag = "_JET_JER_EffectiveNP_1"
if (do_EffectiveNP_2_up):
        tag = "_JET_JER_EffectiveNP_2"
if (do_EffectiveNP_3_up):
        tag = "_JET_JER_EffectiveNP_3"
if (do_EffectiveNP_4_up):
        tag = "_JET_JER_EffectiveNP_4"
if (do_EffectiveNP_5_up):
        tag = "_JET_JER_EffectiveNP_5"
if (do_EffectiveNP_6_up):
        tag = "_JET_JER_EffectiveNP_6"
if (do_EffectiveNP_7restTerm_up):
        tag = "_JET_JER_EffectiveNP_7restTerm"



if (do_JET_Highpt_down) :
        tag = "_JET_SingleParticle_HighPt"
if (do_PunchThrough_MC16_down):
        tag  = "_JET_PunchThrough_MC16"
if (do_Pileup_RhoTopology_down):
        tag = "_JET_Pileup_RhoTopology"
if (do_Pileup_PtTerm_down):
        tag = "_JET_Pileup_PtTerm"
if (do_Pileup_OffsetNPV_down):
        tag = "_JET_Pileup_OffsetNPV"
if (do_JET_Pileup_OffsetMu_down):
        tag = "_JET_Pileup_OffsetMu"
if (do_MUON_SAGITTA_RHO_down):
        tag = "_MUON_SAGITTA_RHO"
if (do_MUON_SCALE_down):
        tag = "_MUON_SCALE"
if (do_MUON_SAGITTA_RESBIAS_down):
        tag = "_MUON_SAGITTA_RESBIAS"
if (do_MUON_MS_down):
        tag = "_MUON_MS"
if (do_MUON_ID_down):
        tag = "_MUON_ID"
if (do_MET_SoftTrk_ResoParp):
        tag = "_MET_SoftTrk_ResoParp"
if (do_MET_SoftTrk_Scale_down):
        tag = "_MET_SoftTrk_Scale"
if (do_EG_SCALE_ALL_down):
        tag = "_EG_SCALE_ALL"
if (do_EG_SCALE_AF2_down):
        tag = "_EG_SCALE_AF2"
if (do_EG_RESOLUTION_ALL_down):
        tag = "_EG_RESOLUTION_ALL"
if (do_JET_Flavor_Response_down):
        tag = "_JET_Flavor_Response"
if (do_MET_SoftTrk_ResoPara):
        tag = "_MET_SoftTrk_ResoPara"
if (do_MET_SoftTrk_ResoParp):
        tag = "_MET_SoftTrk_ResoParp"
if (do_EG_RESOLUTION_ALL_down):
        tag = "_EG_RESOLUTION_ALL"
if (do_JET_Flavor_Response_down):
        tag = "_JET_Flavor_Response"
if (do_JET_Flavor_Composition_down):
        tag = "_JET_Flavor_Composition"
if (do_JET_BJES_Response_down):
        tag = "_JET_BJES_Response"
if (do_JET_EtaIntercalibration_TotalStat_down):
        tag = "_JET_EtaIntercalibration_TotalStat"
if (do_JET_EtaIntercalibration_NonClosure_posEta_down):
        tag = "_JET_EtaIntercalibration_NonClosure_posEta"
if (do_JET_EtaIntercalibration_NonClosure_negEta_down):
        tag = "_JET_EtaIntercalibration_NonClosure_negEta"
if (do_JET_EtaIntercalibration_NonClosure_highE_down):
        tag = "_JET_EtaIntercalibration_NonClosure_highE"
if (do_JET_EtaIntercalibration_NonClosure_2018data_down):
        tag = "_JET_EtaIntercalibration_NonClosure_2018data"
if (do_JET_EtaIntercalibration_Modelling_down):
        tag = "_JET_EtaIntercalibration_Modelling"
if (do_JET_EffectiveNP_Statistical1_down):
        tag = "_JET_EffectiveNP_Statistical1"
if (do_JET_EffectiveNP_Statistical2_down):
        tag = "_JET_EffectiveNP_Statistical2"
if (do_JET_EffectiveNP_Statistical3_down):
        tag = "_JET_EffectiveNP_Statistical3"
if (do_JET_EffectiveNP_Statistical4_down):
        tag = "_JET_EffectiveNP_Statistical4"
if (do_JET_EffectiveNP_Statistical5_down):
        tag = "_JET_EffectiveNP_Statistical5"
if (do_JET_EffectiveNP_Statistical6_down):
        tag = "_JET_EffectiveNP_Statistical6"
if (do_JET_EffectiveNP_Detector1_down):
        tag = "_JET_EffectiveNP_Detector1"
if (do_JET_EffectiveNP_Detector2_down):
        tag = "_JET_EffectiveNP_Detector2"
if (do_JET_EffectiveNP_Modelling1_down):
        tag = "_JET_EffectiveNP_Modelling1"
if (do_JET_EffectiveNP_Modelling2_down):
        tag = "_JET_EffectiveNP_Modelling2"
if (do_JET_EffectiveNP_Modelling3_down):
        tag = "_JET_EffectiveNP_Modelling3"
if (do_JET_EffectiveNP_Modelling4_down):
        tag = "_JET_EffectiveNP_Modelling4"
if (do_JET_EffectiveNP_Mixed1_down):
        tag = "_JET_EffectiveNP_Mixed1"
if (do_JET_EffectiveNP_Mixed2_down):
        tag = "_JET_EffectiveNP_Mixed2"
if (do_JET_EffectiveNP_Mixed3_down):
        tag = "_JET_EffectiveNP_Mixed3"
if (do_EffectiveNP_1_down):
        tag = "_JET_JER_EffectiveNP_1"
if (do_EffectiveNP_2_down):
        tag = "_JET_JER_EffectiveNP_2"
if (do_EffectiveNP_3_down):
        tag = "_JET_JER_EffectiveNP_3"
if (do_EffectiveNP_4_down):
        tag = "_JET_JER_EffectiveNP_4"
if (do_EffectiveNP_5_down):
        tag = "_JET_JER_EffectiveNP_5"
if (do_EffectiveNP_6_down):
        tag = "_JET_JER_EffectiveNP_6"
if (do_EffectiveNP_7restTerm_down):
        tag = "_JET_JER_EffectiveNP_7restTerm"
if (do_ttgamma_AFII):
	tag = "_ttgamma_AFII"
if (do_ttbar_hdamp_var):
	tag = "_ttbar_hdamp_var"
if (do_ttgamma_Herwig7):
	tag = "_ttgamma_Herwig7"
if (do_ttgamma_Herwig7_nonTruthljets):
 	tag = "_ttgamma_Herwig7_nonTruthljets"
if (do_ttgamma_radiation_up):
	tag = "_ttgamma_radiation"
if (do_ttgamma_radiation_down):
	tag = "_ttgamma_radiation"
if (do_ttgamma_var3_up):
        tag = "_ttgamma_var3"
if (do_ttgamma_var3_down):
        tag = "_ttgamma_var3"



if not (do_pileup_UP or do_pileup_DOWN or do_photonSF_effIso_UP or do_photonSF_effIso_DOWN or do_photonSF_ID_UP or do_photonSF_ID_DOWN or do_jvt_UP or do_jvt_DOWN or do_leptonSF_EL_SF_Reco_UP or do_leptonSF_EL_SF_Reco_DOWN or do_leptonSF_EL_SF_ID_UP or do_leptonSF_EL_SF_ID_DOWN or do_leptonSF_EL_SF_Trigger_UP or do_leptonSF_EL_SF_Trigger_DOWN or do_leptonSF_EL_SF_Isol_UP or do_leptonSF_EL_SF_Isol_DOWN or do_muRUp or do_muRDn or do_muFUp or do_muFDn or do_bTagSF_DL1r_77_extrapolation_UP or do_bTagSF_DL1r_77_extrapolation_DOWN or do_bTagSF_DL1r_77_extrapolation_from_charm_UP or do_bTagSF_DL1r_77_extrapolation_from_charm_DOWN or do_JET_Highpt_down or do_JET_Highpt_up or do_PunchThrough_MC16_up or do_PunchThrough_MC16_down or do_Pileup_RhoTopology_down or do_Pileup_RhoTopology_up  or do_PunchThrough_MC16_up or do_Pileup_RhoTopology_up or do_Pileup_PtTerm_up or do_Pileup_OffsetNPV_up or do_JET_Pileup_OffsetMu_up or do_MUON_SAGITTA_RHO_up or do_MUON_SCALE_up  or do_MUON_SAGITTA_RESBIAS_up or do_MUON_MS_up or do_MUON_ID_up
 or do_MET_SoftTrk_ResoPara or do_MET_SoftTrk_ResoParp or do_MET_SoftTrk_Scale_up or do_EG_SCALE_ALL_up or  do_EG_SCALE_AF2_up or do_EG_RESOLUTION_ALL_up or do_JET_Flavor_Response_up or do_JET_Flavor_Composition_up
or do_JET_BJES_Response_up or do_JET_EtaIntercalibration_TotalStat_up or do_JET_EtaIntercalibration_NonClosure_posEta_up or do_JET_EtaIntercalibration_NonClosure_negEta_up or do_JET_EtaIntercalibration_NonClosure_highE_up or do_JET_EtaIntercalibration_NonClosure_2018data_up or do_JET_EtaIntercalibration_Modelling_up or do_JET_EffectiveNP_Statistical1_up or do_JET_EffectiveNP_Statistical2_up or do_JET_EffectiveNP_Statistical3_up or do_JET_EffectiveNP_Statistical4_up or do_JET_EffectiveNP_Statistical5_up or do_JET_EffectiveNP_Statistical6_up or  do_JET_EffectiveNP_Detector1_up or do_JET_EffectiveNP_Detector2_up or  do_JET_EffectiveNP_Modelling1_up or do_JET_EffectiveNP_Modelling2_up or do_JET_EffectiveNP_Modelling3_up or do_JET_EffectiveNP_Modelling4_up or do_JET_JER_DataVsMC_MC16_up or do_JET_EffectiveNP_Mixed1_up or do_JET_EffectiveNP_Mixed2_up or do_JET_EffectiveNP_Mixed3_up or do_EffectiveNP_1_up or do_EffectiveNP_2_up or do_EffectiveNP_3_up or do_EffectiveNP_3_up or do_EffectiveNP_4_up or do_EffectiveNP_5_up or do_EffectiveNP_6_up or do_EffectiveNP_7restTerm_up or do_JET_Highpt_down or do_PunchThrough_MC16_down or do_Pileup_RhoTopology_down or do_Pileup_PtTerm_down or do_Pileup_OffsetNPV_down or do_JET_Pileup_OffsetMu_down or do_MUON_SAGITTA_RHO_down or do_MUON_SCALE_down  or do_MUON_SAGITTA_RESBIAS_down or do_MUON_MS_down or do_MUON_ID_down
 or do_MET_SoftTrk_ResoPara or do_MET_SoftTrk_ResoParp or do_EG_SCALE_ALL_down or do_MET_SoftTrk_Scale_down or  do_EG_SCALE_AF2_down or do_EG_RESOLUTION_ALL_down or do_JET_Flavor_Response_down or do_JET_Flavor_Composition_down
or do_JET_BJES_Response_down or do_JET_EtaIntercalibration_TotalStat_down or do_JET_EtaIntercalibration_NonClosure_posEta_down or do_JET_EtaIntercalibration_NonClosure_negEta_down or do_JET_EtaIntercalibration_NonClosure_highE_down or do_JET_EtaIntercalibration_NonClosure_2018data_down or do_JET_EtaIntercalibration_Modelling_down or do_JET_EffectiveNP_Statistical1_down or do_JET_EffectiveNP_Statistical2_down or do_JET_EffectiveNP_Statistical3_down or do_JET_EffectiveNP_Statistical4_down or do_JET_EffectiveNP_Statistical5_down or do_JET_EffectiveNP_Statistical6_down or  do_JET_EffectiveNP_Detector1_down or do_JET_EffectiveNP_Detector2_down or  do_JET_EffectiveNP_Modelling1_down or do_JET_EffectiveNP_Modelling2_down or do_JET_EffectiveNP_Modelling3_down or do_JET_EffectiveNP_Modelling4_down or do_JET_JER_DataVsMC_MC16_down or do_JET_EffectiveNP_Mixed1_down or do_JET_EffectiveNP_Mixed2_down or do_JET_EffectiveNP_Mixed3_down or do_EffectiveNP_1_down or do_EffectiveNP_2_down or do_EffectiveNP_3_down or do_EffectiveNP_3_down or do_EffectiveNP_4_down or do_EffectiveNP_5_down or do_EffectiveNP_6_down or do_EffectiveNP_7restTerm_down or do_ttgamma_AFII or do_ttbar_hdamp_var or  do_ttgamma_Herwig7 or do_ttgamma_Herwig7_nonTruthljets  or do_ttgamma_radiation_up or  do_ttgamma_radiation_down or do_ttgamma_var3_up or do_ttgamma_var3_down):
    syst = "_"
def doplot(obs, unfold_level):
    if obs.name == "ph_pt":
	hist_name = "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
	hist_name = "ph_dRly"
    if obs.name == "dPhi_lep":
	hist_name = "event_dphill"
    if obs.name == "dEta_lep":
	hist_name = "event_detall"

    if channel == "sinlepton":
	chan_name = "ljets"
    if channel == "dilepton":
	chan_name = "ll"


    if(hist_name == "ph_pt"): #  nominal 
	     train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_ttgamma_nominal") #  nominal 
	     train_truth_nominal   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_ttgamma_nominal")
    else: # nominal
	     train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted") # nominal
	     train_truth_nominal   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted")
    train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_ttgamma_nominal") # nominal
    migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_ttgamma_nominal") # nominal 
    draw_migration_matrix(obs, migration_matrix, "Results_Step5"+tag+syst+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)
###### I have used it for calculating stress


#    if(hist_name == "ph_pt"):
#             train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_stress_weighted_minus") # Nominal_ljet_truth_full_weighted_for_test_stress_weighted Nominal_ljet_truth_full_weighted_for_test_stress_weighted_minus 
#	     train_truth_nominal   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_stress_nominalttgamma_nominal")
#    else:
#             train_truth_nominal   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_stress_nominal")#  h_ph_etaNominal_ljet_truth_full_weighted_for_test_stress_nominal
#	     train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_stress_weighted_minus") # Nominal_ljet_truth_full_weighted_for_test_stress_weighted_minus # Nominal_ljet_truth_full_weighted_for_test_stress_weighted
#    train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_for_test_stress_weighted_minusttgamma_nominal") #Nominal_ll_reco_full_weighted_for_test_stress_weighted_minusttgamma_nominal # Nominal_ll_reco_full_weighted_for_test_stress_weightedttgamma_nominal 
#    migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_for_test_stress_weighted_minusttgamma_nominal") # Nominal_ll_full_weighted_for_test_stress_weighted_minusttgamma_nominal # Nominal_ll_full_weighted_for_test_stress_weightedttgamma_nominal  



#############################

#    if(hist_name == "ph_pt"):
#             train_truth   = unfolding_train_file.Get("hvar_emuch_pl_"+hist_name+"_test_stress_weighted") # hvar_emuch_pl_ph_pt_train_stress
#    else:
#             train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted")
#    train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_test_stress_weighted")
#    migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_train_stress") # h2_ph_ptNominal_ll_train_stress


#    if(syst == "_"): # do_ttgamma_radiation_up or  do_ttgamma_radiation_down or do_ttgamma_var3_up or do_ttgamma_var3_down
#        if(hist_name == "ph_pt"):
#                train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_ttgamma_nominal")
#        else:
#                train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted")
#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_ttgamma_nominal")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_ttgamma_nominal")
#    else:
#        if(hist_name == "ph_pt"):
#                train_truth   = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_for_test_ttgamma_nominal")
#        else:
#                train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted")
#    train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted"+syst+"_ttgamma_nominal")
#    migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted"+syst+"_ttgamma_nominal")	




#    draw_migration_matrix(obs, migration_matrix, "Results_Step5"+tag+syst+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name) #  it could be use only for systematics 

#    draw_migration_matrix(obs, migration_matrix, "Results_Step_5_test"+syst+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)  # it could be use only for  nominal
#    draw_migration_matrix(obs, migration_matrix, "Results_Step_5"+syst+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)

#    draw_migration_matrix(obs, migration_matrix, "Results_Step_5_v11_new_stress_minus"+syst+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name) # correct file for linearity test

#    draw_migration_matrix(obs, migration_matrix, "Results_Step_5_v11_from_Amartya"+syst+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)
    draw_eff_plots(train_reco, train_truth, migration_matrix, obs, unfold_level)
    draw_acceptance (train_truth_nominal, migration_matrix, obs, unfold_level)
#pdb.set_trace()
def draw_acceptance(truth, mig_mat ,obs, level):

    """ function to draw efficiency and efficiency plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import os
    import sys

    TH1F.SetDefaultSumw2()
    gROOT.SetBatch(True)
    dir_path = "EffPlots"
    #print(truth.name)
    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.05)
    AtlasStyle.SetPadBottomMargin( 0.2)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()

    c5 = TCanvas("c","c", 0, 0, 600, 600)
    c5.SetLeftMargin(0.14)
    proYnew = truth.Clone()
    outHistFile = TFile("outHistFile_v11_new_amartya" + str(syst) + str(hist_name) + ".root" ,"RECREATE")
#    outHistFile = TFile("outHistFile_v11_new_stress" + str(syst) + str(hist_name) + ".root" ,"RECREATE") # eff_fout = TFile("Results_Step5_Stress_v11_100_300John_N" + str(syst) + str(hist_name)  + ".root","RECREATE") ;
    outHistFile.cd()
    proYnew.Write("truth_distribution")
    mig_mat.Write("mig_mat")
    gROOT.cd()
    outHistFile.Close()
print("acceptance is finished")


def draw_eff_plots(nominal, truth, migration, obs, level):

    """ function to draw efficiency and efficiency plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import os
    import sys

    TH1D.SetDefaultSumw2()
    gROOT.SetBatch(True)
    print("problem is not understood")
    dir_path = "Results_Step5"+tag+syst
#    dir_path = "Results"+syst+"Step5_NLO_prod_ver11_new_amartya" # for amartya ntuple test
#    dir_path = "Results"+syst+"Step5_NLO_prod_ver11_new_ljets_stress_minus" # dir_path = "Results"+syst+"Step5_NLO_prod_ver11_ljets" #  Results_Step5_NLO_prod_ver11_ljets#  #dir_path = "Results_Step5"+tag+syst #dir_path = "Results"+syst+"Step5" #dir_path = "Results_Step5"
    if obs.name == "ph_pt":
	hist_name = "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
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
    print("COLZText is going to be printed")
    #migration.Draw ("COLZTEXT") 
    projectionX = migration.ProjectionX()  #Npart_reco
    projectionXnew = nominal.Clone()
    for bin_x in range(1, projectionX.GetNbinsX()+1):
        if not(projectionX.GetBinContent(bin_x) ==0):
            projectionXnew.SetBinContent(bin_x, projectionX.GetBinContent(bin_x))
            projectionXnew.SetBinError(bin_x, projectionX.GetBinError(bin_x))
    print("Problem is not understood")
    oneMinusfout = projectionXnew.Clone("oneMinusfout")
    oneMinusfout.Divide(nominal)  #nominal is Nreco
    SetOwnership(oneMinusfout,0)

    projectionY = migration.ProjectionY()
    projectionYnew = truth.Clone()
    for bin_y in range(1, projectionY.GetNbinsX()+1):
        if not(projectionY.GetBinContent(bin_y) ==0):
            projectionYnew.SetBinContent(bin_y, projectionY.GetBinContent(bin_y))
            projectionYnew.SetBinError(bin_y, projectionY.GetBinError(bin_y))
    efficiency = projectionYnew.Clone("efficiency")
    efficiency.Divide(truth)
    SetOwnership(efficiency,0)

    new_efficiency = TH1D()
    new_efficiency = TH1D(efficiency.GetName() + "_new", ";" + efficiency.GetXaxis().GetTitle() + ";" + efficiency.GetXaxis().GetTitle(),\
                      efficiency.GetNbinsX(), 0., efficiency.GetNbinsX())
    for bin_x in range(1, efficiency.GetNbinsX()+1):
        new_efficiency.SetBinContent(bin_x, efficiency.GetBinContent(bin_x))
        new_efficiency.SetBinError(bin_x, efficiency.GetBinError(bin_x))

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
    if not(syst == "_") and not (do_muRUp or do_muRDn or do_muFUp or do_muFDn):
    	eff_fout = TFile("Results_Step5_v11" + str(tag) + str(syst) + str(hist_name)  + ".root","RECREATE");
    else:
#        eff_fout = TFile("Results_Step5_v11_new_amartya" + str(syst) + str(hist_name)  + ".root","RECREATE") ;
#	eff_fout = TFile("Results_Step5_Stress_v11_new_minus" + str(syst) + str(hist_name)  + ".root","RECREATE") ; # Stress
	eff_fout = TFile("Results_Step5_v11" + str(syst) + str(hist_name)  + ".root","RECREATE") ; # nominal
#	eff_fout = TFile("Results_Step5_Stress_v11_100_300John_N" + str(syst) + str(hist_name)  + ".root","RECREATE") ; # Stress 
#    eff_fout = TFile("eff_fout.root" ,"RECREATE")

    eff_fout.cd()
    proYnew.Write("truth_distribution")
    migration.Write("mig_matr")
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

    from ROOT import TH2F, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership
    import cmath, math

    ###-- Configure the style to account for the z-axis labels --###
    gROOT.SetBatch(True)
    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.15)
    AtlasStyle.SetPadBottomMargin( 0.2)
    AtlasStyle.SetPadLeftMargin(   0.15)
    AtlasStyle.SetPaintTextFormat(".2f") # decimal format
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()
    if "parton" in name:
        al.set_palette("blue",99)
    else:
        al.set_palette("green",99)
    
    c1 = TCanvas("c1","c1", 0, 0, 600, 600)
    new_matrix = TH2F() #TH2D()
    new_matrix = TH2F(matrix.GetName() + "_new", ";" + matrix.GetXaxis().GetTitle() + ";" + matrix.GetYaxis().GetTitle(),\
                      matrix.GetNbinsX(), 0., matrix.GetNbinsX(),\
                      matrix.GetNbinsY(), 0., matrix.GetNbinsY())

    for bin_x in range(1, matrix.GetNbinsX()+1):
        new_matrix.GetXaxis().SetBinLabel(bin_x, "")
        for bin_y in range(1, matrix.GetNbinsY()+1):
	    bincontent = matrix.GetBinContent(bin_x, bin_y)
	    if (abs(bincontent) < 0.1):
		bincontent = 0
#		new_matrix.SetBinContent(bin_x, bin_y, math.floor(0.0000))

            new_matrix.SetBinContent(bin_x, bin_y, bincontent)
            new_matrix.GetYaxis().SetBinLabel(bin_y, "")

    for bin_y in range(1, matrix.GetNbinsY()+1):
	norm = 0
	#print (matrix.GetNbinsX())
        for bin_x in range(1, matrix.GetNbinsX()+1):
            norm += new_matrix.GetBinContent(bin_x, bin_y)
        for bin_x in range(1, matrix.GetNbinsX()+1):
            new_matrix.SetBinContent(bin_x, bin_y, new_matrix.GetBinContent(bin_x, bin_y)/norm)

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
    new_matrix.SetMarkerSize(1.5);
    if matrix.GetNbinsX() < 13 and matrix.GetNbinsY() < 13:
        new_matrix.Draw("COLZ TEXT")
    else:
        new_matrix.Draw("COLZ")

    t = TText();
    t.SetTextSize(0.02);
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
     if obs.name == "dR_lep_ph": hist_name = "ph_dRly"
     if (do_PunchThrough_MC16_up or  do_PunchThrough_MC16_down):
	     unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_PunchThrough_AFII/build/JET_PunchThrough_AFIIttgamma_nominal.root", "READ")
     if (do_JET_Highpt_up or do_JET_Highpt_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_SingleParticle_HighPt/unfoldinputs/build/JET_SingleParticle_HighPtttgamma_nominal.root", "READ")
     if (do_Pileup_RhoTopology_up or do_Pileup_RhoTopology_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_Pileup/JET_Pileup_RhoTopology/unfoldinputs/build/JET_Pileup_RhoTopologyttgamma_nominal.root", "READ")
     if (do_Pileup_PtTerm_up or do_Pileup_PtTerm_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_Pileup/JET_Pileup_PtTerm/unfoldinputs/build/JET_Pileup_PtTermttgamma_nominal.root", "READ")
     if (do_Pileup_OffsetNPV_up or do_Pileup_OffsetNPV_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_Pileup/Pileup_OffsetNPV/unfoldinputs/build/JET_Pileup_OffsetNPVttgamma_nominal.root", "READ")
     if (do_JET_Pileup_OffsetMu_up or do_JET_Pileup_OffsetMu_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_Pileup/JET_Pileup_OffsetMu/unfoldinputs/build/JET_Pileup_OffsetMuttgamma_nominal.root", "READ")
     if (do_MUON_SAGITTA_RHO_up or do_MUON_SAGITTA_RHO_down):
	     unfolding_train_file  = TFile("/eos/user/b/bbatool/MUON_SAGITTA_RHO/unfoldinputs/build/MUON_SAGITTA_RHOttgamma_nominal.root", "READ")
     if (do_MUON_SCALE_up or do_MUON_SCALE_down):
	     unfolding_train_file  = TFile("/eos/user/b/bbatool/MUON_SCALE/unfoldinputs/build/MUON_SCALEttgamma_nominal.root", "READ")
     if (do_MUON_SAGITTA_RESBIAS_up or do_MUON_SAGITTA_RESBIAS_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/MUON_SAGITTA_RESBIAS/unfoldinputs/build/MUON_SAGITTA_RESBIASttgamma_nominal.root", "READ")
     if (do_MUON_ID_up or do_MUON_ID_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/MUON_ID/unfoldinputs/build/MUON_IDttgamma_nominal.root", "READ")
     if (do_MUON_MS_up or do_MUON_MS_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/MUON_MS/unfoldinputs/build/MUON_MSttgamma_nominal.root", "READ")
     if (do_MET_SoftTrk_ResoPara):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/MET_SoftTrk_ResoPara/unfoldinputs/build/MET_SoftTrk_ResoParattgamma_nominal.root", "READ")
     if (do_MET_SoftTrk_ResoParp):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/MET_SoftTrk_ResoPerp/unfoldinputs/build/MET_SoftTrk_ResoPerpttgamma_nominal.root", "READ")

     if (do_MET_SoftTrk_Scale_up or do_MET_SoftTrk_Scale_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/MET_SoftTrk_Scale/unfoldinputs/build/MET_SoftTrk_Scalettgamma_nominal.root", "READ")

     if (do_EG_RESOLUTION_ALL_up or do_EG_RESOLUTION_ALL_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/EG_RESOLUTION_ALL/unfoldinputs/build/EG_RESOLUTION_ALLttgamma_nominal.root", "READ")

     if (do_EG_SCALE_ALL_up or do_EG_SCALE_ALL_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/EG_SCALE_ALL/unfoldinputs/build/EG_SCALE_ALLttgamma_nominal.root", "READ")

     if (do_EG_SCALE_AF2_up or do_EG_SCALE_AF2_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/EG_SCALE_AF2/unfoldinputs/build/EG_SCALE_AF2ttgamma_nominal.root", "READ")

     if (do_JET_Flavor_Response_up or do_JET_Flavor_Response_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_Flavor_Response/unfoldinputs/build/JET_Flavor_Responsettgamma_nominal.root", "READ")

     if (do_JET_Flavor_Composition_up or do_JET_Flavor_Composition_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_Flavor_Composition/unfoldinputs/build/JET_Flavor_Compositionttgamma_nominal.root", "READ")

     if (do_JET_BJES_Response_up or do_JET_BJES_Response_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_BJES_Response/unfoldinputs/build/JET_BJES_Responsettgamma_nominal.root", "READ")

     if (do_JET_EtaIntercalibration_TotalStat_up or do_JET_EtaIntercalibration_TotalStat_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EtaIntercalibration/JET_EtaIntercalibration_TotalStat/unfoldinputs/build/JET_EtaIntercalibration_TotalStatttgamma_nominal.root", "READ")

     if (do_JET_EtaIntercalibration_NonClosure_posEta_up or do_JET_EtaIntercalibration_NonClosure_posEta_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EtaIntercalibration/JET_EtaIntercalibration_NonClosure_posEta/unfoldinputs/build/JET_EtaIntercalibration_NonClosure_posEtattgamma_nominal.root", "READ")
     if (do_JET_EtaIntercalibration_NonClosure_negEta_up or do_JET_EtaIntercalibration_NonClosure_negEta_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EtaIntercalibration/JET_EtaIntercalibration_NonClosure_negEta/unfoldinputs/build/JET_EtaIntercalibration_NonClosure_negEtattgamma_nominal.root", "READ")
     if (do_JET_EtaIntercalibration_NonClosure_highE_up or do_JET_EtaIntercalibration_NonClosure_highE_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EtaIntercalibration/JET_EtaIntercalibration_NonClosure_highE/unfoldinputs/build/JET_EtaIntercalibration_NonClosure_highEttgamma_nominal.root", "READ")

     if (do_JET_EtaIntercalibration_NonClosure_2018data_up or do_JET_EtaIntercalibration_NonClosure_2018data_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EtaIntercalibration/JET_EtaIntercalibration_NonClosure_2018data/unfoldinputs/build/JET_EtaIntercalibration_NonClosure_2018datattgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Statistical1_up or do_JET_EffectiveNP_Statistical1_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Statistical/JET_EffectiveNP_Statistical1/unfoldinputs/build/JET_EffectiveNP_Statistical1ttgamma_nominal.root", "READ")

     if (do_JET_EffectiveNP_Statistical2_up or do_JET_EffectiveNP_Statistical2_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Statistical/JET_EffectiveNP_Statistical2/unfoldinputs/build/JET_EffectiveNP_Statistical2ttgamma_nominal.root", "READ")

     if (do_JET_EffectiveNP_Statistical3_up or do_JET_EffectiveNP_Statistical3_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Statistical/JET_EffectiveNP_Statistical3/unfoldinputs/build/JET_EffectiveNP_Statistical3ttgamma_nominal.root", "READ")

     if (do_JET_EffectiveNP_Statistical4_up or do_JET_EffectiveNP_Statistical4_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Statistical/JET_EffectiveNP_Statistical4/unfoldinputs/build/JET_EffectiveNP_Statistical4ttgamma_nominal.root", "READ")

     if (do_JET_EffectiveNP_Statistical5_up or do_JET_EffectiveNP_Statistical5_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Statistical/JET_EffectiveNP_Statistical5/unfoldinputs/build/JET_EffectiveNP_Statistical5ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Statistical6_up or do_JET_EffectiveNP_Statistical6_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Statistical/JET_EffectiveNP_Statistical6/unfoldinputs/build/JET_EffectiveNP_Statistical6ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Detector1_up or do_JET_EffectiveNP_Detector1_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Detector/JET_EffectiveNP_Detector1/unfoldinputs/build/JET_EffectiveNP_Detector1ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Detector2_up or do_JET_EffectiveNP_Detector2_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Detector/JET_EffectiveNP_Detector2/unfoldinputs/build/JET_EffectiveNP_Detector2ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Modelling1_up or do_JET_EffectiveNP_Modelling1_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Modelling/JET_EffectiveNP_Modelling1/unfoldinputs/build/JET_EffectiveNP_Modelling1ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Modelling2_up or do_JET_EffectiveNP_Modelling2_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Modelling/JET_EffectiveNP_Modelling2/unfoldinputs/build/JET_EffectiveNP_Modelling2ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Modelling3_up or do_JET_EffectiveNP_Modelling3_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Modelling/JET_EffectiveNP_Modelling3/unfoldinputs/build/JET_EffectiveNP_Modelling3ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Modelling4_up or do_JET_EffectiveNP_Modelling4_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Modelling/JET_EffectiveNP_Modelling4/unfoldinputs/build/JET_EffectiveNP_Modelling4ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Mixed1_up or do_JET_EffectiveNP_Mixed1_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Mixed/JET_EffectiveNP_Mixed1/unfoldinputs/build/JET_EffectiveNP_Mixed1ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Mixed2_up or do_JET_EffectiveNP_Mixed2_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Mixed/JET_EffectiveNP_Mixed2/unfoldinputs/build/JET_EffectiveNP_Mixed2ttgamma_nominal.root", "READ")
     if (do_JET_EffectiveNP_Mixed3_up or do_JET_EffectiveNP_Mixed3_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_EffectiveNP_Mixed/JET_EffectiveNP_Mixed3/unfoldinputs/build/JET_EffectiveNP_Mixed3ttgamma_nominal.root", "READ")

     if (do_EffectiveNP_1_up or do_EffectiveNP_1_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_1/unfoldinputs/build/JET_JER_EffectiveNP_1ttgamma_nominal.root", "READ")
     if (do_EffectiveNP_2_up or do_EffectiveNP_2_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_2/unfoldinputs/build/JET_JER_EffectiveNP_2ttgamma_nominal.root", "READ")
     if (do_EffectiveNP_3_up or do_EffectiveNP_3_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_3/unfoldinputs/build/JET_JER_EffectiveNP_3ttgamma_nominal.root", "READ")
     if (do_EffectiveNP_4_up or do_EffectiveNP_4_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_4/unfoldinputs/build/JET_JER_EffectiveNP_4ttgamma_nominal.root", "READ")
     if (do_EffectiveNP_5_up or do_EffectiveNP_5_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_5/unfoldinputs/build/JET_JER_EffectiveNP_5ttgamma_nominal.root", "READ")
     if (do_EffectiveNP_6_up or do_EffectiveNP_6_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_6/unfoldinputs/build/JET_JER_EffectiveNP_6ttgamma_nominal.root", "READ")
     if (do_EffectiveNP_7restTerm_up or do_EffectiveNP_7restTerm_down):
             unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_JER_EffectiveNP/EffectiveNP_7restTerm/unfoldinputs/build/JET_JER_EffectiveNP_7restTermttgamma_nominal.root", "READ")
     if (do_ttgamma_AFII):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/ttgammaAFII/build/ttgamma_NLO_prod_AFII_v11ttgamma_nominal.root", "READ")
     if (do_ttbar_hdamp_var):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/ttbar_hdamp_var/build/ttbar_hdamp_var_v11ttgamma_nominal.root", "READ")
     if (do_ttgamma_Herwig7):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/ttgamma_NLO_prod_H7/build/ttgamma_NLO_prod_H7_v11ttgamma_nominal.root", "READ")
     if (do_ttgamma_Herwig7_nonTruthljets):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/ttgamma_NLO_prod_var3c_nonTruthLjets/build/ttgamma_NLO_prod_var3c_nonTruthLjets_v11ttgamma_nominal.root", "READ")
     if (do_ttgamma_radiation_down):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/radiation_down/build/ttgamma_NLO_prod_radiation_down_v11ttgamma_nominal.root", "READ")
     if (do_ttgamma_radiation_up ):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/radiation_up/build/ttgamma_NLO_prod_radiation_up_v11ttgamma_nominal.root", "READ")
     if (do_ttgamma_var3_up):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/ttgamma_NLO_prod_var3cUp/build/ttgamma_NLO_prod_var3cUp_v11ttgamma_nominal.root", "READ")
     if (do_ttgamma_var3_down):
             unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/systematics/ttgamma_NLO_prod_var3cDown/build/ttgamma_NLO_prod_var3cDown_v11ttgamma_nominal.root", "READ")


     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/unfoldinputs/build/ttgamma_NLO_prod_v11_latestttgamma_nominal.root","READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/Stress_Test/build/ttgamma_NLO_prod_stress_test_v11_fromAmartyattgamma_nominal.root","READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/Stress_Test/build/ttgamma_NLO_prod_stress_test_v11_newttgamma_nominal.root","READ")
#     unfolding_train_file  = TFile("/eos/home-b/bbatool/EFT_sample_plots/nominal/unfoldinputs/version11/Stress_Test/build/ttgamma_NLO_prod_stress_test_v11_100_300ttgamma_nominal.root","READ") 
#     unfolding_train_file  = TFile("/eos/user/b/bbatool/JETs_Systematics/JET_SingleParticle_HighPt/unfoldinputs/build/JET_SingleParticle_HighPtttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/UnfoldInputs/unfoldinputs/build/PL2_emu_mc16ade_ttgamma_nominal.root", "READ") # that was for nominal 
#     unfolding_train_file1 =  
#     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/Johns_file_for_Binish/forBinish/30_03_20_unfolding_inputs_rootfiles/PL5_emu_mc16ade_ttgamma_nominal_emuonly.410389.root", "READ")
     if do_particle:
        doplot(obs, "particle")
     if do_parton:
        doplot(obs, "parton")
