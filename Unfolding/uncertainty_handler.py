from ROOT          import TH1D
from unfold_helper import id_generator, generate_json
from pdg_rounding  import pdgRound
from copy          import copy
from array         import array
from observable    import Observable
from ROOT import *
from unfold_config import CHANNELS
from unfold_config import PREFIT
import atlas_labels_13 as al

import unfold_config as config
n_iter                = config.NUMBER_OF_ITERATIONS
channel = CHANNELS
channel_name = channel

if channel == "sinlepton": channel_name ="single lepton"
if channel == "dilepton": channel_name ="dilepton"

"""
    This tool is designed to output several things:
        - Full systematic tables
        - Summary systematic tables
        - Output covariance matrices
        - Calculate p-values

    Total uncertainty calculation:
        Uncertainties are summed according to their sign rather than their "UP/DOWN" name. Uncertainties that 
        are positive are added to the total up variation, uncertainties that are negative are added to the total
        down variation.

    Uncertianty symmetry convention:
        In the full systematic tables, the uncertainties are quoted individually exactly as they appear in the 
        code with their original sign. One-sided systematics, or systematics with only an up variation and no 
        down variation, should all be obvious from these tables. In the summary tables, if a systematic is 
        one-sided (i.e. both up and down variations have the same sign) or is asymmetric (i.e. there is only one
        variations, such as JER) then the uncertainty is symmeterised and the sign preserved. 

    Covariance calculations:
        When calculating the total, and individual covariance matrices, uncertainties are symmeterised by taking
        the largest variation in the up and down shift (sign is not important as only the uncertainties square
        are used).

"""

groups = [
	  ["SIGNAL",       "t#bar{t}#gamma/tW#gamma modelling", "1", "1"],   #uncomment when starting adding signal syst
          ["EXP",       "Exp. systematics", "2", "1"],
          ]

if channel == "sinlepton": 
    groups += [
	  ["Ttbar", "t#bar{t} modelling", "3", "2"],
	  ["BKG",     "Other bkg. modelling", "4", "2"],
    ]
else:
    groups += [
#	["Z#gamma",     "Z#gamma modelling", "3", "2"],
#	["BKG",     "Other bkg. modelling", "4", "2"],
	["BKG",     "Bkg. modelling", "4", "2"],
    ]

postfitstring = "_postFit"
if PREFIT == True:
    postfitstring = ""

###-- Registered systematics --###
if CHANNELS == "sinlepton":
    systematics = [
               #["PPT_prompt_Up"+postfitstring,		 		"PPT", "UP", True],
               #["PPT_prompt_Down"+postfitstring,				"PPT", "DOWN", True],	
	       # ["PPT_hfake_Up"+postfitstring,                  "PPT", "UP", True],
	       # ["PPT_hfake_Down"+postfitstring,                  "PPT", "DOWN", True],
	       # ["PPT_hfake_isolation_Up"+postfitstring,        "PPT", "UP", True],
	       # ["PPT_hfake_isolation_Down"+postfitstring,        "PPT", "DOWN", True],
               # ["PPT_efake_Up"+postfitstring,		 			"PPT", "UP", True],
               # ["PPT_efake_Down"+postfitstring,				"PPT", "DOWN", True],
	       ["luminosity_Up"+postfitstring,				"EXP",     "UP", True],
               ["luminosity_Down"+postfitstring, 				"EXP",     "DOWN",   True],
	       ["EG_SCALE_ALL_SN_Up"+postfitstring,				"EXP", "UP", True],
               ["EG_SCALE_ALL_SN_Down"+postfitstring,			"EXP", "DOWN", True],
               ["EG_RESOLUTION_ALL_SN_Up"+postfitstring,			"EXP", "UP", True],
               ["EG_RESOLUTION_ALL_SN_Down"+postfitstring,			"EXP", "DOWN", True],
                ["JET_21NP_JET_BJES_Response_SN_Up"+postfitstring,		"EXP",       "UP", True],
                ["JET_21NP_JET_BJES_Response_SN_Down"+postfitstring,          "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_1_SN_Up"+postfitstring,	         "EXP",       "UP", True],   	
                ["JET_21NP_JET_EffectiveNP_1_SN_Down"+postfitstring,           "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_2_SN_Up"+postfitstring,              "EXP",       "UP", True],
                ["JET_21NP_JET_EffectiveNP_2_SN_Down"+postfitstring,            "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_3_SN_Up"+postfitstring,              "EXP",       "UP", True],
                ["JET_21NP_JET_EffectiveNP_3_SN_Down"+postfitstring,            "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_4_SN_Up"+postfitstring,               "EXP",       "UP", True],
                ["JET_21NP_JET_EffectiveNP_4_SN_Down"+postfitstring,             "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_5_SN_Up"+postfitstring,               "EXP",       "UP", True],
                ["JET_21NP_JET_EffectiveNP_5_SN_Down"+postfitstring,             "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_6_SN_Up"+postfitstring,                "EXP",       "UP", True],     
                ["JET_21NP_JET_EffectiveNP_6_SN_Down"+postfitstring,              "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_7_SN_Up"+postfitstring,                 "EXP",       "UP", True],
                ["JET_21NP_JET_EffectiveNP_7_SN_Down"+postfitstring,               "EXP",       "DOWN", True],
                ["JET_21NP_JET_EffectiveNP_8restTerm_SN_Up"+postfitstring,         "EXP",       "UP", True],
                ["JET_21NP_JET_EffectiveNP_8restTerm_SN_Down"+postfitstring,       "EXP",       "DOWN", True],
                ["JET_21NP_JET_EtaIntercalibration_Modelling_SN_Up"+postfitstring,   "EXP",       "UP", True],   
                ["JET_21NP_JET_EtaIntercalibration_Modelling_SN_Down"+postfitstring,    "EXP",       "DOWN", True],
                ["JET_21NP_JET_EtaIntercalibration_NonClosure_SN_Up"+postfitstring,        "EXP",       "UP", True],
                ["JET_21NP_JET_EtaIntercalibration_NonClosure_SN_Down"+postfitstring,      "EXP",       "DOWN", True],
                ["JET_21NP_JET_EtaIntercalibration_TotalStat_SN_Up"+postfitstring,          "EXP",       "UP", True],     
                ["JET_21NP_JET_EtaIntercalibration_TotalStat_SN_Down"+postfitstring,        "EXP",       "DOWN", True],
                ["JET_21NP_JET_Flavor_Composition_Signal_SN_Up"+postfitstring,		"EXP",       "UP", True],
                ["JET_21NP_JET_Flavor_Composition_Signal_SN_Down"+postfitstring,		"EXP",       "DOWN", True],
		["JET_21NP_JET_Flavor_Composition_Hfake_SN_Up"+postfitstring,           "EXP" , "UP", True],
		["JET_21NP_JET_Flavor_Composition_Hfake_SN_Down"+postfitstring,         "EXP" , "DOWN", True],
		["JET_21NP_JET_Flavor_Composition_Efake_SN_Up"+postfitstring,           "EXP" , "UP", True],
		["JET_21NP_JET_Flavor_Composition_Efake_SN_Down"+postfitstring,         "EXP" , "DOWN", True],
		["JET_21NP_JET_Flavor_Composition_Prompt_SN_Up"+postfitstring,           "EXP" , "UP", True],
		["JET_21NP_JET_Flavor_Composition_Prompt_SN_Down"+postfitstring,         "EXP" , "DOWN", True],
                ["JET_21NP_JET_Flavor_Response_SN_Up"+postfitstring,                         "EXP",       "UP", True],
                ["JET_21NP_JET_Flavor_Response_SN_Down"+postfitstring,                       "EXP",       "DOWN", True],
                ["JET_21NP_JET_Pileup_OffsetMu_SN_Up"+postfitstring,                          "EXP",       "UP", True],
		["JET_21NP_JET_Pileup_OffsetMu_SN_Down"+postfitstring,                        "EXP",       "DOWN", True],
                ["JET_21NP_JET_Pileup_OffsetNPV_SN_Up"+postfitstring,                        "EXP",       "UP", True],
                ["JET_21NP_JET_Pileup_OffsetNPV_SN_Down"+postfitstring,                      "EXP",       "DOWN", True],
                ["JET_21NP_JET_Pileup_PtTerm_SN_Up"+postfitstring,                            "EXP",       "UP", True],     
                ["JET_21NP_JET_Pileup_PtTerm_SN_Down"+postfitstring,                          "EXP",       "DOWN", True],
		["JET_21NP_JET_Pileup_RhoTopology_signal_SN_Up"+postfitstring,                        "EXP",       "UP", True],
                ["JET_21NP_JET_Pileup_RhoTopology_signal_SN_Down"+postfitstring,                      "EXP",       "DOWN", True],
		["JET_21NP_JET_Pileup_RhoTopology_Hfake_SN_Up"+postfitstring,           "EXP" , "UP", True],
		["JET_21NP_JET_Pileup_RhoTopology_Hfake_SN_Down"+postfitstring,         "EXP" , "DOWN", True],
		["JET_21NP_JET_Pileup_RhoTopology_Efake_SN_Up"+postfitstring,           "EXP" , "UP", True],
		["JET_21NP_JET_Pileup_RhoTopology_Efake_SN_Down"+postfitstring,         "EXP" , "DOWN", True],
		["JET_21NP_JET_Pileup_RhoTopology_prompt_SN_Up"+postfitstring,           "EXP" , "UP", True],
		["JET_21NP_JET_Pileup_RhoTopology_prompt_SN_Down"+postfitstring,         "EXP" , "DOWN", True],
                ["JET_21NP_JET_PunchThrough_MC15_SN_Up"+postfitstring,                         "EXP",       "UP", True],
                ["JET_21NP_JET_PunchThrough_MC15_SN_Down"+postfitstring,                       "EXP",       "DOWN", True],
                ["JET_21NP_JET_SingleParticle_HighPt_SN_Up"+postfitstring,                      "EXP",       "UP", True],
                ["JET_21NP_JET_SingleParticle_HighPt_SN_Down"+postfitstring,                    "EXP",       "DOWN", True],
                ["JET_JER_SINGLE_NP_SN_Up"+postfitstring,					"EXP", "UP",  True],
                ["JET_JER_SINGLE_NP_SN_Down"+postfitstring,                                    "EXP", "DOWN", True],
                ["MUON_ID_SN_Up"+postfitstring,						 "EXP", "UP",  True],
                ["MUON_ID_SN_Down"+postfitstring,						 "EXP", "DOWN", True],
                ["MUON_MS_SN_Up"+postfitstring,					         "EXP", "UP",  True],
                ["MUON_MS_SN_Down"+postfitstring,                                              "EXP", "DOWN", True],
                ["MUON_SAGITTA_RESBIAS_SN_Up"+postfitstring,			   		 "EXP", "UP",  True],
                ["MUON_SAGITTA_RESBIAS_SN_Down"+postfitstring,                                 "EXP", "DOWN", True],
                ["MUON_SAGITTA_RHO_SN_Up"+postfitstring,					 "EXP", "UP",  True],
                ["MUON_SAGITTA_RHO_SN_Down"+postfitstring,                                     "EXP", "DOWN", True],
                ["MUON_SCALE_SN_Up"+postfitstring,						 "EXP", "UP",  True],
                ["MUON_SCALE_SN_Down"+postfitstring,                                           "EXP", "DOWN", True],
                ["MET_SoftTrk_ResoPara_SN_Up"+postfitstring, 					"EXP", "UP",  True],
                ["MET_SoftTrk_ResoPara_SN_Down"+postfitstring,                                 "EXP", "DOWN", True],
                ["MET_SoftTrk_ResoPerp_SN_Up"+postfitstring,  				"EXP", "UP",  True],
                ["MET_SoftTrk_ResoPerp_SN_Down"+postfitstring,                                 "EXP", "DOWN", True],
                ["MET_SoftTrk_Scale_SN_Up"+postfitstring,			 		 "EXP", "UP", True],
		["MET_SoftTrk_Scale_SN_Down"+postfitstring,			 		 "EXP", "DOWN", True],
	        ["pileup_SN_Up"+postfitstring,                                 "EXP",   "UP",   True],
                ["pileup_SN_Down"+postfitstring,                               "EXP",   "DOWN", True],
                ["leptonSF_EL_SF_Trigger_SN_Down"+postfitstring,                              "EXP", "DOWN", True],
                ["leptonSF_EL_SF_Reco_SN_Up"+postfitstring,                                   "EXP", "UP",  True],
                ["leptonSF_EL_SF_Reco_SN_Down"+postfitstring,                                 "EXP", "DOWN", True],
                ["leptonSF_EL_SF_ID_SN_Up"+postfitstring,                                     "EXP", "UP",  True],
                ["leptonSF_EL_SF_ID_SN_Down"+postfitstring,                                   "EXP", "DOWN", True],
                ["leptonSF_EL_SF_Isol_SN_Up"+postfitstring,                                   "EXP", "UP",  True],
                ["leptonSF_EL_SF_Isol_SN_Down"+postfitstring,                                 "EXP", "DOWN", True],
                ["leptonSF_MU_SF_Trigger_STAT_SN_Up"+postfitstring,                           "EXP", "UP",  True],
                ["leptonSF_MU_SF_Trigger_STAT_SN_Down"+postfitstring,                         "EXP", "DOWN", True],
                ["leptonSF_MU_SF_Trigger_SYST_SN_Up"+postfitstring,				"EXP", "UP",  True],
                ["leptonSF_MU_SF_Trigger_SYST_SN_Down"+postfitstring,                         "EXP", "DOWN", True],
                ["leptonSF_MU_SF_ID_STAT_SN_Up"+postfitstring,                                "EXP", "UP",  True],
                ["leptonSF_MU_SF_ID_STAT_SN_Down"+postfitstring,                              "EXP", "DOWN", True],
                ["leptonSF_MU_SF_ID_SYST_SN_Up"+postfitstring,                                "EXP", "UP",  True],
                ["leptonSF_MU_SF_ID_SYST_SN_Down"+postfitstring,                              "EXP", "DOWN", True],
                ["leptonSF_MU_SF_ID_STAT_LOWPT_SN_Up"+postfitstring,                          "EXP", "UP",  True],
                ["leptonSF_MU_SF_ID_STAT_LOWPT_SN_Down"+postfitstring,                        "EXP", "DOWN", True],
                ["leptonSF_MU_SF_ID_SYST_LOWPT_SN_Up"+postfitstring,                          "EXP", "UP",  True],
                ["leptonSF_MU_SF_ID_SYST_LOWPT_SN_Down"+postfitstring,                        "EXP", "DOWN", True],
                ["leptonSF_MU_SF_Isol_STAT_SN_Up"+postfitstring,				"EXP", "UP", True],
                ["leptonSF_MU_SF_Isol_STAT_SN_Down"+postfitstring,                            "EXP", "DOWN",  True],
                ["leptonSF_MU_SF_Isol_SYST_SN_Up"+postfitstring,                              "EXP", "UP", True],
		["leptonSF_MU_SF_Isol_SYST_SN_Down"+postfitstring,                            "EXP", "DOWN",  True],
                ["leptonSF_MU_SF_TTVA_STAT_SN_Up"+postfitstring,                              "EXP", "UP", True],
                ["leptonSF_MU_SF_TTVA_STAT_SN_Down"+postfitstring,                            "EXP", "DOWN",  True],
                ["leptonSF_MU_SF_TTVA_SYST_SN_Up"+postfitstring,				"EXP", "UP", True],	
                ["leptonSF_MU_SF_TTVA_SYST_SN_Down"+postfitstring,				 "EXP", "DOWN", True],
	        ["ph_SF_eff_SN_Up"+postfitstring  ,                           "EXP",   "UP", True],
	        ["ph_SF_eff_SN_Down"+postfitstring  ,				"EXP",   "Down", True],
                ["ph_SF_lowiso_SN_Up"+postfitstring,				"EXP",   "UP", True],
                ["ph_SF_lowiso_SN_Down"+postfitstring,                         "EXP",   "Down", True],
                ["ph_SF_trkiso_SN_Up"+postfitstring,				"EXP",   "UP", True],   	
                ["ph_SF_trkiso_SN_Down"+postfitstring,                         "EXP",   "Down", True],
	        ["jvt_SN_Up"+postfitstring   ,                                 "EXP",       "UP", True],
	        ["jvt_SN_Dwon"+postfitstring   ,                               "EXP",       "Down", True],
		["bTagSF_Continuous_extrapolation_from_charm_SN_Up"+postfitstring,      "EXP",     "UP",   True],     
                ["bTagSF_Continuous_extrapolation_from_charm_SN_Down"+postfitstring,     "EXP",     "Down",   True],
                ["bTagSF_Continuous_eigenvars_B0_SN_Up"+postfitstring,	      		   "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B0_SN_Down"+postfitstring, 	           "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B01_SN_Up"+postfitstring,	                   "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B01_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B02_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B02_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B03_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B03_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B04_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B04_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B05_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B05_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B06_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B06_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B07_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B07_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B08_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B08_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B09_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B09_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True], 
                ["bTagSF_Continuous_eigenvars_B10_SN_Up"+postfitstring,                    "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B10_SN_Down"+postfitstring,                  "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B11_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B11_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B12_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B12_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B13_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B13_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B14_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B14_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B15_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
		["bTagSF_Continuous_eigenvars_B15_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B16_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B16_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B17_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B17_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B18_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B18_SN_Down"+postfitstring,                   "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B19_SN_Up"+postfitstring,                     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B19_SN_Down"+postfitstring,		    	 "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B20_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B20_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B21_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B21_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B22_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B22_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B23_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B23_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B24_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B24_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B25_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B25_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B26_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B26_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B27_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B27_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B28_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B28_SN_Down"+postfitstring,                       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_B29_SN_Up"+postfitstring,                         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_B29_SN_Down"+postfitstring,                        "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C0_SN_Up"+postfitstring,                           "EXP",     "DOWN",   True],
		["bTagSF_Continuous_eigenvars_C0_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C1_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C1_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C2_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C2_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C3_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C3_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C4_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C4_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C5_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C5_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C6_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C6_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C7_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C7_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C8_SN_Up"+postfitstring,                            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C8_SN_Down"+postfitstring,                          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C9_SN_Up"+postfitstring,     			"EXP",     "UP",   True], 	
                ["bTagSF_Continuous_eigenvars_C9_SN_Down"+postfitstring,                       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C10_SN_Up"+postfitstring,                        "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C10_SN_Down"+postfitstring,                      "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C11_SN_Up"+postfitstring,                        "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C11_SN_Down"+postfitstring,                      "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_C12_SN_Up"+postfitstring,                        "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_C12_SN_Down"+postfitstring,                       "EXP",     "DOWN",   True], 
                ["bTagSF_Continuous_eigenvars_C13_SN_Up"+postfitstring,    			 "EXP",     "UP",   True], 
                ["bTagSF_Continuous_eigenvars_C13_SN_Down"+postfitstring,		         "EXP",     "DWON",   True], 
                ["bTagSF_Continuous_eigenvars_C14_SN_Up"+postfitstring,                          "EXP",     "UP",   True], 
                ["bTagSF_Continuous_eigenvars_C14_SN_Down"+postfitstring,			 "EXP",     "DWON",   True],  
               ["bTagSF_Continuous_eigenvars_Light0_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light0_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
	       ["bTagSF_Continuous_eigenvars_Light1_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light1_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
	       ["bTagSF_Continuous_eigenvars_Light2_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light2_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
	       ["bTagSF_Continuous_eigenvars_Light3_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light3_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
               ["bTagSF_Continuous_eigenvars_Light4_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light4_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
               ["bTagSF_Continuous_eigenvars_Light5_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light5_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
	       ["bTagSF_Continuous_eigenvars_Light6_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light6_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
               ["bTagSF_Continuous_eigenvars_Light7_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light7_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
               ["bTagSF_Continuous_eigenvars_Light8_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light8_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
	       ["bTagSF_Continuous_eigenvars_Light9_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light9_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
               ["bTagSF_Continuous_eigenvars_Light10_SN_Up"+postfitstring,     "EXP",     "UP",   True],
               ["bTagSF_Continuous_eigenvars_Light10_SN_Down"+postfitstring,   "EXP",     "DOWN",   True],
		[ "bTagSF_Continuous_eigenvars_Light11_SN_Up"+postfitstring,     "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light11_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light12_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light12_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light13_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light13_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light14_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light14_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light15_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light15_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light16_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light16_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light17_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light17_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light18_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light18_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light19_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light19_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light20_SN_Up"+postfitstring,      "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light20_SN_Down"+postfitstring,    "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light21_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light21_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light22_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light22_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light23_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light23_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light24_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light24_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light25_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light25_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light26_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light26_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light27_SN_Up"+postfitstring,       "EXP",     "UP",   True],
		["bTagSF_Continuous_eigenvars_Light27_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light28_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light28_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light29_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light29_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light30_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light30_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light31_SN_Up"+postfitstring,       "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light31_SN_Down"+postfitstring,     "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light32_SN_Up"+postfitstring,        "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light32_SN_Down"+postfitstring,      "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light33_SN_Up"+postfitstring,         "EXP",     "UP",   True],        
                ["bTagSF_Continuous_eigenvars_Light33_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light34_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light34_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light35_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light35_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light36_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light36_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light37_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light37_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light38_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light38_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light39_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light39_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light40_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light40_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light41_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light41_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
		["bTagSF_Continuous_eigenvars_Light42_SN_Up"+postfitstring,         "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light42_SN_Down"+postfitstring,       "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light43_SN_Up"+postfitstring,          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light43_SN_Down"+postfitstring,        "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light44_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light44_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light45_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light45_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light46_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light46_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light47_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light47_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light48_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light48_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light49_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light49_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light50_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light50_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light51_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light51_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light52_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light52_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light53_SN_Up"+postfitstring,           "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light53_SN_Down"+postfitstring,         "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light54_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light54_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light55_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light55_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light56_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light56_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
		[  "bTagSF_Continuous_eigenvars_Light57_SN_Up"+postfitstring,          "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light57_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light58_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light58_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light59_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light59_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light60_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light60_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light61_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light61_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light62_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light62_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light63_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light63_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light64_SN_Up"+postfitstring,            "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light64_SN_Down"+postfitstring,          "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light65_SN_Up"+postfitstring,             "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light65_SN_Down"+postfitstring,           "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light66_SN_Up"+postfitstring,		  "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light66_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light67_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light67_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light68_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light68_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light69_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light69_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light70_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light70_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light71_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light71_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light72_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light72_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light73_SN_Up"+postfitstring,              "EXP",     "UP",   True],
		["bTagSF_Continuous_eigenvars_Light73_SN_Down"+postfitstring,              "EXP",     "DOWN",   True],
		["bTagSF_Continuous_eigenvars_Light74_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light74_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light75_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light75_SN_Down"+postfitstring,            "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light76_SN_Up"+postfitstring,              "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light76_SN_Down"+postfitstring,             "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light77_SN_Up"+postfitstring,               "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light77_SN_Down"+postfitstring,              "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light78_SN_Up"+postfitstring,                "EXP",     "UP",   True],
                ["bTagSF_Continuous_eigenvars_Light78_SN_Down"+postfitstring,              "EXP",     "DOWN",   True],
                ["bTagSF_Continuous_eigenvars_Light79_SN_Up"+postfitstring,                "EXP",     "UP",   True],
		["bTagSF_Continuous_eigenvars_Light79_SN_Down"+postfitstring,              "EXP",     "DOWN",   True],
		["SIGNAL_QCDScale_Up_preFit", "SIGNAL", "Up", True],
    		["SIGNAL_QCDScale_Down_preFit", "SIGNAL", "Down", True],
    		["SIGNAL_ISRFSR_Up_preFit", "SIGNAL", "Up", True],
    		["SIGNAL_ISRFSR_Down_preFit", "SIGNAL", "Down", True],
    		["SIGNAL_PS_Up_preFit", "SIGNAL", "Up", True],
    		["SIGNAL_PS_Down_preFit", "SIGNAL", "Down", True],
    		["SIGNAL_PDF_Up_preFit", "SIGNAL", "Up", True],
    		["SIGNAL_PDF_Down_preFit", "SIGNAL", "Down", True],
    		["SIGNAL_MCStat_Up_preFit", "SIGNAL", "Up", True],
    		["SIGNAL_MCStat_Down_preFit", "SIGNAL", "Down", True],
	        ["ttbar_ISRFSR_Up"+postfitstring, "Ttbar", "UP", True],
                ["ttbar_ISRFSR_Down"+postfitstring, "Ttbar", "DOWN", True],
                ["ttbar_Sherpa_Up"+postfitstring,    "Ttbar", "UP", True],
                ["ttbar_Sherpa_Down"+postfitstring,  "Ttbar", "DOWN", True],
                ["ttbar_Scale_Up"+postfitstring,    "Ttbar", "UP", True],
                ["ttbar_Scale_Down"+postfitstring,  "Ttbar", "DOWN", True],
                ["hadFake_sf_BkgSubtraction_rest_SN_Up"+postfitstring,   "BKG", "UP", True],
                ["hadFake_sf_BkgSubtraction_rest_SN_Down"+postfitstring, "BKG", "DOWN", True],
		["hadFake_dd_1cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_1cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_2cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_2cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_3cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_3cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_4cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_4cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_5cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_5cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_1uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_1uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_2uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_2uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_3uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_3uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_4uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_4uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_dd_5uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_dd_5uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_1cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_1cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_2cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_2cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_3cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_3cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_4cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_4cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_5cnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_5cnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_1uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_1uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_2uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_2uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_3uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_3uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_4uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_4uncnv_Down"+postfitstring, "BKG", "Down", True],
		["hadFake_sf_thetaMC_5uncnv_Up"+postfitstring, "BKG", "Up", True],
		["hadFake_sf_thetaMC_5uncnv_Down"+postfitstring, "BKG", "Down", True],
	        ["efake_sources_SL_Up"+postfitstring,       "BKG", "UP", True],
                ["efake_sources_SL_Down"+postfitstring,   "BKG", "DOWN", True],
	        ["efake_sf_RangeDown_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_RangeDown_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_BkgFunc_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_BkgFunc_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_SigFunc_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_SigFunc_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_TypeC_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_TypeC_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_Stat_Pt2Eta4_Up"+postfitstring,  "BKG", "UP", True],
                [ "efake_sf_Stat_Pt2Eta4_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_Stat_Pt3Eta3_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_Stat_Pt3Eta3_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_Stat_Pt4Eta1_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_Stat_Pt4Eta1_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_Stat_Pt4Eta2_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_Stat_Pt4Eta2_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_Stat_Pt4Eta3_Up"+postfitstring, "BKG", "UP", True],
                [ "efake_sf_Stat_Pt4Eta3_Down"+postfitstring,"BKG", "DOWN", True],
                [ "efake_sf_Stat_Pt4Eta5_Up"+postfitstring,   "BKG", "UP", True],
                [ "efake_sf_Stat_Pt4Eta5_Down"+postfitstring,"BKG", "DOWN", True],
                ["Lepfake_Up"+postfitstring,					"BKG", "UP", True],
                ["Lepfake_Down"+postfitstring,					"BKG", "DOWN", True],
                ["Other_Zy_Up"+postfitstring,					"BKG", "UP", True],
                ["Other_Zy_Down"+postfitstring,				"BKG", "DOWN", True],
                ["Other_VV_Up"+postfitstring   ,				"BKG", "UP", True],
                ["Other_VV_Down"+postfitstring,				"BKG", "DOWN", True],
                ["Other_ST_Up"+postfitstring   ,				"BKG", "UP", True],
                ["Other_ST_Down"+postfitstring,				"BKG", "DOWN", True],
		["Other_ttV_Up"+postfitstring,				"BKG", "UP", True],
		["Other_ttV_Down"+postfitstring,                             "BKG", "DOWN", True],
		["Wphoton_muR_S_Up"+postfitstring, "BKG", "Up", True],
		["Wphoton_muR_S_Down"+postfitstring, "BKG", "Down", True],
    ]

if CHANNELS == "sinlepton" and PREFIT == True:
    systematics += [
		["Statonly_PostfitWy_Up"+postfitstring,				"BKG", "UP", True],
		["Statonly_PostfitWy_Down"+postfitstring,                             "BKG", "DOWN", True],
    ]

if CHANNELS == "dilepton":
    systematics = [
    	       ["muR_Up_tty_nominal_Wty", "SIGNAL", "Up", True],
    	       ["muR_Down_tty_nominal_Wty", "SIGNAL", "Down", True],
    	       ["muF_Up_tty_nominal_Wty", "SIGNAL", "Up", True],
    	       ["muF_Down_tty_nominal_Wty", "SIGNAL", "Down", True],
    	       ["Herwig7_Up_tty_nominal_Wty", "SIGNAL", "Up", True],
    	       ["Herwig7_Down_tty_nominal_Wty", "SIGNAL", "Down", True],
    	       ["var3c_Up_tty_nominal_Wty", "SIGNAL", "Up", True],
    	       ["var3c_Down_tty_nominal_Wty", "SIGNAL", "Down", True],
    	       ["PDF_Up_tty_nominal_Wty", "SIGNAL", "Up", True],
    	       ["PDF_Down_tty_nominal_Wty", "SIGNAL", "Down", True],
    	       ["nominal_tty_muR_Up_Wty", "SIGNAL", "Up", True],
    	       ["nominal_tty_muR_Down_Wty", "SIGNAL", "Down", True],
    	       ["nominal_tty_muF_Up_Wty", "SIGNAL", "Up", True],
    	       ["nominal_tty_muF_Down_Wty", "SIGNAL", "Down", True],
    	       ["nominal_tty_Herwig7_Up_Wty", "SIGNAL", "Up", True],
    	       ["nominal_tty_Herwig7_Down_Wty", "SIGNAL", "Down", True],
    	       ["nominal_tty_xsec_unc_Up_Wty", "SIGNAL", "Up", True],
    	       ["nominal_tty_xsec_unc_Down_Wty", "SIGNAL", "Down", True],
#	       ["Wty_muR_Up"+postfitstring, "BKG", "UP", True],
#	       ["Wty_muR_Down"+postfitstring, "BKG", "Down", True],
#	       ["Wty_muF_Up"+postfitstring, "BKG", "UP", True],
#	       ["Wty_muF_Down"+postfitstring, "BKG", "Down", True],
#	       ["Wty_PS_model_Up"+postfitstring, "BKG", "UP", True],
#	       ["Wty_PS_model_Down"+postfitstring, "BKG", "Down", True],
#	       ["Wty_xsec_unc_Up"+postfitstring, "BKG", "UP", True],
#	       ["Wty_xsec_unc_Down"+postfitstring, "BKG", "Down", True],
#	       ["Wty_reweighting_Up"+postfitstring, "BKG", "UP", True],
#	       ["Wty_reweighting_Down"+postfitstring, "BKG", "Down", True],
#	       ["Other_muR_Up", "BKG", "UP", True],
#	       ["Other_muR_Down", "BKG", "DOWN", True],
#	       ["Other_muF_Up", "BKG", "UP", True],
#	       ["Other_muF_Down", "BKG", "DOWN", True],
#	       ["Other_var3c_Up", "BKG", "UP", True],
#	       ["Other_var3c_Down", "BKG", "DOWN", True],
#	       ["Other_PS_model_Up", "BKG", "UP", True],
#	       ["Other_PS_model_Down", "BKG", "DOWN", True],
	       ["ttbar_muR_shape_Shape_Up", "BKG", "UP", True],
	       ["ttbar_muR_shape_Shape_Down", "BKG", "DOWN", True],
	       ["ttbar_muF_shape_Shape_Up", "BKG", "UP", True],
	       ["ttbar_muF_shape_Shape_Down", "BKG", "DOWN", True],
	       ["ttbar_var3c_shape_Shape_Up", "BKG", "UP", True],
	       ["ttbar_var3c_shape_Shape_Down", "BKG", "DOWN", True],
	       ["ttbar_hdamp_shape_Shape_Up", "BKG", "UP", True],
	       ["ttbar_hdamp_shape_Shape_Down", "BKG", "DOWN", True],
               ["ttbar_PS_model_shape_Shape_Up", "BKG", "UP", True],
               ["ttbar_PS_model_shape_Shape_Down", "BKG", "DOWN", True],
#               ["ttbar_ME_Up", "BKG", "UP", True],
#               ["ttbar_ME_Down", "BKG", "DOWN", True],   
               ["Hfakes_norm_Up", "BKG", "UP", True],
               ["Hfakes_norm_Down", "BKG", "DOWN", True],
               ["Efakes_norm_Up", "BKG", "UP", True],
               ["Efakes_norm_Down", "BKG", "DOWN", True],
               ["Prompt_y_norm_Up", "BKG", "UP", True],
               ["Prompt_y_norm_Down", "BKG", "DOWN", True],
               ["lumi_Up"+postfitstring, "EXP",     "UP", True],
               ["lumi_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_pileup_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_pileup_Down"+postfitstring,  "EXP",     "DOWN",   True],
               ["weight_jvt_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_jvt_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_EL_SF_Trigger_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_EL_SF_Trigger_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_EL_SF_Reco_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_EL_SF_Reco_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_EL_SF_ID_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_EL_SF_ID_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_EL_SF_Isol_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_EL_SF_Isol_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_Trigger_STAT_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_Trigger_STAT_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_Trigger_SYST_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_Trigger_SYST_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_ID_STAT_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_ID_STAT_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_ID_SYST_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_ID_SYST_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_ID_STAT_LOWPT_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_ID_STAT_LOWPT_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_ID_SYST_LOWPT_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_ID_SYST_LOWPT_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_Isol_STAT_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_Isol_STAT_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_Isol_SYST_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_Isol_SYST_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_TTVA_STAT_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_TTVA_STAT_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_leptonSF_MU_SF_TTVA_SYST_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_leptonSF_MU_SF_TTVA_SYST_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_photonSF_ID_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_photonSF_ID_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["weight_photonSF_effIso_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_photonSF_effIso_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["EG_RESOLUTION_ALL_Up"+postfitstring, "EXP",     "UP", True],
               ["EG_RESOLUTION_ALL_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["EG_SCALE_AF2_Up"+postfitstring, "EXP",     "UP", True],
               ["EG_SCALE_AF2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["EG_SCALE_ALL_Up"+postfitstring,  "EXP",     "UP", True],
               ["EG_SCALE_ALL_Down"+postfitstring, "EXP",     "DOWN",   True],
               ["CategoryReduction_JET_BJES_Response_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_BJES_Response_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Detector1_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Detector1_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Detector2_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Detector2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Mixed1_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Mixed1_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Mixed2_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Mixed2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Mixed3_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Mixed3_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling1_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling1_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling2_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling3_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling3_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling4_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Modelling4_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical1_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical1_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical2_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical3_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical3_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical4_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical4_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical5_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical5_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical6_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EffectiveNP_Statistical6_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EtaIntercalibration_Modelling_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_EtaIntercalibration_Modelling_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EtaIntercalibration_NonClosure_highE_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EtaIntercalibration_NonClosure_highE_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EtaIntercalibration_NonClosure_negEta_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EtaIntercalibration_NonClosure_negEta_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EtaIntercalibration_NonClosure_posEta_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EtaIntercalibration_NonClosure_posEta_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_EtaIntercalibration_TotalStat_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_EtaIntercalibration_TotalStat_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_Flavor_Composition_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_Flavor_Composition_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_Flavor_Response_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_Flavor_Response_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_DataVsMC_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_DataVsMC_Down"+postfitstring,  "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_DataVsMC_AFII_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_DataVsMC_AFII_Down"+postfitstring,  "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_1_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_1_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_2_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_3_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_3_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_4_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_4_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_5_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_5_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_6_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_6_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_JER_EffectiveNP_7restTerm_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_JER_EffectiveNP_7restTerm_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_Pileup_OffsetMu_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_Pileup_OffsetMu_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_Pileup_OffsetNPV_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_Pileup_OffsetNPV_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_Pileup_PtTerm_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_Pileup_PtTerm_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_Pileup_RhoTopology_Up"+postfitstring,  "EXP",     "UP", True],
               ["CategoryReduction_JET_Pileup_RhoTopology_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_PunchThrough_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_PunchThrough_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_PunchThrough_AFII_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_PunchThrough_AFII_Down"+postfitstring, "EXP",     "DOWN", True],
               ["CategoryReduction_JET_SingleParticle_HighPt_Up"+postfitstring, "EXP",     "UP", True],
               ["CategoryReduction_JET_SingleParticle_HighPt_Down"+postfitstring, "EXP",     "DOWN", True],
               ["MET_SoftTrk_ResoPara_Up"+postfitstring, "EXP",     "UP", True],
               ["MET_SoftTrk_ResoPara_Down"+postfitstring, "EXP",     "DOWN", True],
               ["MET_SoftTrk_ResoPerp_Up"+postfitstring, "EXP",     "UP", True],
               ["MET_SoftTrk_ResoPerp_Down"+postfitstring, "EXP",     "DOWN", True],
               ["MET_SoftTrk_Scale_Up"+postfitstring, "EXP",     "UP", True],
               ["MET_SoftTrk_Scale_Down"+postfitstring,  "EXP",     "DOWN", True],
               ["MUON_ID_Up"+postfitstring, "EXP",     "UP", True],
               ["MUON_ID_Down"+postfitstring, "EXP",     "DOWN", True],
               ["MUON_MS_Up"+postfitstring, "EXP",     "UP", True],
               ["MUON_MS_Down"+postfitstring, "EXP",     "DOWN", True],
               ["MUON_SAGITTA_RESBIAS_Up"+postfitstring, "EXP",     "UP", True],
               ["MUON_SAGITTA_RESBIAS_Down"+postfitstring,  "EXP",     "DOWN", True],
               ["MUON_SAGITTA_RHO_Up"+postfitstring, "EXP",     "UP", True],
               ["MUON_SAGITTA_RHO_Down"+postfitstring, "EXP",     "DOWN", True],
               ["MUON_SCALE_Up"+postfitstring, "EXP",     "UP", True],
               ["MUON_SCALE_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B0_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B0_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B1_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B1_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B2_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B2_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B3_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B3_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B4_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B4_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B5_Up"+postfitstring, "EXP",     "UP", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B5_Down"+postfitstring, "EXP",     "DOWN", True],
               ["weight_bTagSF_MV2c10_Continuous_eigenvars_B6_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B6_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B7_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B7_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B8_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B8_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B9_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B9_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B10_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B10_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B11_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B11_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B12_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B12_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B13_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B13_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B14_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B14_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B15_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B15_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B16_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B16_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B17_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B17_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B18_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B18_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B19_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B19_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B20_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B20_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B21_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B21_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B22_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B22_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B23_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B23_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B24_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B24_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B25_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B25_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B26_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B26_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B27_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B27_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B28_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B28_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B29_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B29_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B30_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B30_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B31_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B31_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B32_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B32_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B33_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B33_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B34_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B34_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B35_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B35_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B36_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B36_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B37_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B37_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B38_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B38_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B39_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B39_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B40_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B40_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B41_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B41_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B42_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B42_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B43_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B43_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B44_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_B44_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C0_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C0_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C1_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C1_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C2_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C2_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C3_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C3_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C4_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C4_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C5_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C5_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C6_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C6_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C7_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C7_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C8_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C8_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C9_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C9_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C10_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C10_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C11_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C11_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C12_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C12_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C13_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C13_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C14_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C14_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C15_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C15_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C16_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C16_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C17_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C17_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C18_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C18_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C19_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_C19_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light0_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light0_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light1_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light1_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light2_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light2_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light3_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light3_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light4_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light4_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light5_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light5_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light6_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light6_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light7_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light7_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light8_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light8_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light9_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light9_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light10_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light10_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light11_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light11_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light12_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light12_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light13_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light13_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light14_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light14_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light15_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light15_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light16_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light16_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light17_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light17_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light18_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light18_Down"+postfitstring, "EXP",     "Down", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light19_Up"+postfitstring, "EXP",     "UP", True],
		["weight_bTagSF_MV2c10_Continuous_eigenvars_Light19_Down"+postfitstring, "EXP",     "Down", True],
    ]

############################################
###--         HELPER FUNCTIONS         --###
############################################

def strip_name(name):

    return name.replace("_Up_postFit","").replace("_Down_postFit","").replace("_Up_preFit","").replace("_Down_preFit","").replace("_Up","").replace("_Down","")

def is_up(name):

    if "_Up" in name:
        return True
    else:
        return False

def is_down(name):

    if "_Down" in name:
        return True
    else:
        return False

def get_list(hist):

    entries = []
    for i in range(1, hist.GetNbinsX()+1):
        entries.append(hist.GetBinContent(i))
    return entries

############################################
###--              CLASSES             --###
############################################

class Uncertainty:

    """ Class to hold systematic uncertainty information """

    def __init__(self, observable=Observable(), name="TEMP", group="NONE", symmetric=False, add_to_total=True, diff_index=-1):
        self.obs          = observable
        self.name         = strip_name(name)
        self.group        = group
        self.up           = []
        self.down         = []
        self.add_to_total = add_to_total
        self.symmetric    = symmetric
        self.diff_index   = diff_index
        if self.up == [] or self.down == []:
            self.reset()

    def reset(self):
        if self.obs.double_differential:
            self.up   = [0.]*self.obs.nbins[self.diff_index]
            self.down = [0.]*self.obs.nbins[self.diff_index]
        else:
            self.up   = [0.]*self.obs.nbins
            self.down = [0.]*self.obs.nbins

    def add(self, name="NONE", hist=TH1D()):

        assert strip_name(name) == self.name, "Name given "+str(strip(name))+" doesn't match the name of this systematic "+str(self.name)

        uncertainties = [0.]*len(self.up)

        for bin_x in range(1,hist.GetNbinsX()+1):
            uncertainties[bin_x-1] = hist.GetBinContent(bin_x)

        if is_up(name):
            self.up   = uncertainties
        elif is_down(name):
            self.down = uncertainties
        else:
            print "Could not identify if this was up or down:",name
            self.up = uncertainties

    def is_one_sided(self):

        one_sided = False
        for i in range(len(self.up)):
            if self.up[i]*self.down[i] > 0:
                one_sided = True
            if self.up[i] == 0 and not self.down[i] ==0:
                one_sided = True
            if self.down[i] == 0 and not self.up[i] ==0:
                one_sided = True

        return one_sided

    def get_symmetric(self):

        ###-- Sign is always preserved --###

        sym  = [0.]*len(self.up)
        sign = 1        

        for i in range(len(self.up)):
            entry = abs(self.up[i])
            if self.up[i] < 0:
                sign = -1

            if abs(self.down[i]) > entry:
                entry = abs(self.down[i])
                if self.down[i] > 0:
                    sign = -1

            sym[i] = entry*sign

        return sym

    def Print(self):

        print "Uncertainty: Name  = ",self.name
        print "             Group = ",self.group
        print "         Symmetric = ",self.symmetric
        print "      Add to total = ",self.add_to_total
        print "                UP = ",self.up
        print "              DOWN = ",self.down        

    def get_latex_line(self, dp = 1, cut_bins = 0, min_bin = 0, max_bin = -1):

        """ Return a latex-formatted string for this uncertainty. """

        string = self.name.replace("_", " ") + " & "
        nbins  = len(self.up)

        ###-- Construct the return string --###
        for i in range(nbins):

            value_up   = self.up[i]
            value_down = self.down[i]

            rounded_value_up   = round(value_up, dp)
            rounded_value_down = round(value_down, dp)

            ###-- For individual uncertainties (which only go into the big tables) we are going to quote everything properly --###

            if abs(value_up) < 10**(-dp):
                string = string +" & $^{0.0}" 
            else:
                string = string + " & $^{" + str(rounded_value_up) + "}"                    
                
            if abs(value_down) < 10**(-dp):
                string = string +"_{0.0} $"  
            else:
                string = string + "_{" + str(rounded_value_down) + "}$"

        string = string + " \\\\ \n"

        if not string.count("$")%2 == 0:
            print "WARNING, odd number of $ characters in latex line",self.name,self.group
            print string
            raw_input("WAIT")
        return string

    def get_covariance_matrix(self):

        """ Return a covariance matrix. Assumes you have numpy setup """

        import numpy as np

        entries = self.get_symmetric()
        covariance_matrix = np.matrix([[0.0]*len(entries)]*len(entries)) 

        for y in range(0, len(entries)):
            for x in range(0, len(entries)):
                x_entry = entries[x]
                y_entry = entries[y]
                covariance_matrix[x,y] = x_entry * y_entry

        return covariance_matrix


class SystematicGroup():

    def __init__(self, observable=Observable(), name = "TEMP", group = "NONE", latex_name = "", diff_index = -1, color = 1, line_style = 1):
        self.obs                    = observable
        self.name                   = name ###-- e.g. LEPTON 
        self.group                  = group
        self.latex_name             = latex_name ###-- e.g. "Jet Energy Scale"
        self.diff_index             = diff_index
	self.color		    = color
	self.line_style		    = line_style
        self.included_uncertainties = []
        if self.obs.double_differential:
            self.total_up               = [0.]*self.obs.nbins[self.diff_index]
            self.total_down             = [0.]*self.obs.nbins[self.diff_index]   
            self.total_up_relative      = [0.]*self.obs.nbins[self.diff_index]
            self.total_down_relative    = [0.]*self.obs.nbins[self.diff_index]        
        else:
            self.total_up               = [0.]*self.obs.nbins
            self.total_down             = [0.]*self.obs.nbins   
            self.total_up_relative      = [0.]*self.obs.nbins
            self.total_down_relative    = [0.]*self.obs.nbins        

    def add_uncertainty(self, uncertainty):

        """ Adds an uncertainty, always symmetrically """

        up   = uncertainty.up
        down = uncertainty.down

        if uncertainty.is_one_sided() or uncertainty.symmetric == "ASYM":
            up   = uncertainty.get_symmetric()
            down = uncertainty.get_symmetric()

            for entry in range(len(up)):
                self.total_up[entry]   = (self.total_up[entry]**2   + up[entry]**2)**0.5
                self.total_down[entry] = (self.total_down[entry]**2 + down[entry]**2)**0.5           

        else:
            for entry in range(len(up)):
                if uncertainty.up[entry] > 0:
                    self.total_up[entry]   = (self.total_up[entry]**2   + up[entry]**2)**0.5
                else:
                    self.total_down[entry] = (self.total_down[entry]**2 + up[entry]**2)**0.5

            for entry in range(len(down)):
                if uncertainty.down[entry] > 0:
                    self.total_up[entry]   = (self.total_up[entry]**2   + down[entry]**2)**0.5
                else:
                    self.total_down[entry] = (self.total_down[entry]**2 + down[entry]**2)**0.5

        self.included_uncertainties.append(uncertainty)

    def calculate_relative_total(self, nominal):

        """ Call this after you're done adding the uncertianites """

        for i in range(len(self.total_up_relative)):
            self.total_up_relative[i]   = round(100.*self.total_up[i]/nominal[i],2)
            self.total_down_relative[i] = round(100.*self.total_down[i]/nominal[i],2)           
	    if not config.QUIET:
		print "Current total group relative sys for bin", i, self.total_up_relative[i]

    def get_latex_line(self, dp = 1, relative=True):

        """ Return a latex-formatted string for this uncertainty. """

        string = self.latex_name
        nbins  = len(self.total_up)

        ###-- Construct the return string --###
        for i in range(nbins):

            value_up   = self.total_up[i]
            value_down = self.total_down[i]
            if relative:
                value_up   = self.total_up_relative[i]
                value_down = self.total_down_relative[i]

            rounded_value_up   = round(value_up,   dp)
            rounded_value_down = round(value_down, dp)

            ###-- For summary tables, always use +/- --###
            if abs(value_up) < 10**(-dp):
                string = string + " & $\pm 0.0 $"            
            else:
                string = string + " & $\pm " + str(rounded_value_down) + "$"

        string = string + "\\\\ \n"

        if not string.count("$")%2 == 0:
            print "WARNING, odd number of $ characters in latex line",self.name,self.group
            print string
            raw_input("WAIT")
        return string

    def reset(self):
        self.total_up   = [0.]*len(self.total_up)
        self.total_down = [0.]*len(self.total_up)

    def print_info(self,nominal):
        print ""
        print "GROUP: ",self.group
        print "    UP  :",self.total_up_relative
        print "    DOWN:",self.total_down_relative
        print "    Included uncertainties:"
        for i in self.included_uncertainties:
	    tmp_up   = [0.]*len(nominal)
            tmp_down = [0.]*len(nominal)
	    for j in range(len(nominal)):
		tmp_up[j] = round(100*i.up[j]/nominal[j],2)
		tmp_down[j] = round(100*i.down[j]/nominal[j],2)
            print "        - ",i.name
            print "        - :  UP  : ",tmp_up
            print "        - :  DOWN: ",tmp_down


class UncertaintyHandler:

    def __init__(self, observable=Observable(), name="DEFAULT", truth_level="parton", normalise=False, diff_index=-1):

        self.obs                      = observable
        self.name                     = name
        self.truth_level              = truth_level
        self.normalise                = normalise
        self.diff_index               = diff_index       
        self.nominal                  = []
	self.nominal_hist	      = TH1D()
        self.data                     = []
        self.predictions              = []
        self.groups                   = []
        self.uncertainties            = []
	self.added_sys		      = []
        if self.diff_index == -1:
            self.total_syst_up            = [0.]*self.obs.nbins
            self.total_syst_down          = [0.]*self.obs.nbins
            self.total_stat_up            = [0.]*self.obs.nbins
            self.total_stat_down          = [0.]*self.obs.nbins
            self.total_up                 = [0.]*self.obs.nbins
            self.total_down               = [0.]*self.obs.nbins
            self.total_syst_up_relative   = [0.]*self.obs.nbins
            self.total_syst_down_relative = [0.]*self.obs.nbins
            self.total_stat_up_relative   = [0.]*self.obs.nbins
            self.total_stat_down_relative = [0.]*self.obs.nbins
            self.total_up_relative        = [0.]*self.obs.nbins
            self.total_down_relative      = [0.]*self.obs.nbins
	    self.stat_uncertainty         = [0.]*self.obs.nbins
        else:
            self.total_syst_up            = [0.]*self.obs.nbins[self.diff_index]
            self.total_syst_down          = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_up            = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_down          = [0.]*self.obs.nbins[self.diff_index]
            self.total_up                 = [0.]*self.obs.nbins[self.diff_index]
            self.total_down               = [0.]*self.obs.nbins[self.diff_index]
            self.total_syst_up_relative   = [0.]*self.obs.nbins[self.diff_index]
            self.total_syst_down_relative = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_up_relative   = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_down_relative = [0.]*self.obs.nbins[self.diff_index]
            self.total_up_relative        = [0.]*self.obs.nbins[self.diff_index]
            self.total_down_relative      = [0.]*self.obs.nbins[self.diff_index]

        ###-- Setup all the individual uncertainties and groups --###
        for group in groups:
	    print group, self.obs, group[0], group[1]
            temp = SystematicGroup(observable=self.obs, name=self.obs.name + "_" + group[0], group=group[0], latex_name=group[1], diff_index=diff_index, color = group[2], line_style=group[3])
            self.groups.append(temp)

        previous_systematic = ""
        for systematic in systematics:
            if not strip_name(systematic[0]) == previous_systematic:
                temp = Uncertainty(observable=self.obs, name=strip_name(systematic[0]), group=systematic[1], symmetric=systematic[2], add_to_total=systematic[3], diff_index=diff_index)
                self.uncertainties.append(temp)
            previous_systematic = strip_name(systematic[0])

    def reset(self):
        for group in self.groups:
            group.reset()
        for uncertainty in self.uncertainties:
            uncertainty.reset()
        if self.diff_index == -1:
            self.total_syst_up            = [0.]*self.obs.nbins
            self.total_syst_down          = [0.]*self.obs.nbins
            self.total_stat_up            = [0.]*self.obs.nbins
            self.total_stat_down          = [0.]*self.obs.nbins
            self.total_up                 = [0.]*self.obs.nbins
            self.total_down               = [0.]*self.obs.nbins
            self.total_syst_up_relative   = [0.]*self.obs.nbins
            self.total_syst_down_relative = [0.]*self.obs.nbins
            self.total_stat_up_relative   = [0.]*self.obs.nbins
            self.total_stat_down_relative = [0.]*self.obs.nbins
            self.total_up_relative        = [0.]*self.obs.nbins
            self.total_down_relative      = [0.]*self.obs.nbins
	    self.stat_uncertainty         = [0.]*self.obs.nbins
        else:
            self.total_syst_up            = [0.]*self.obs.nbins[self.diff_index]
            self.total_syst_down          = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_up            = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_down          = [0.]*self.obs.nbins[self.diff_index]
            self.total_up                 = [0.]*self.obs.nbins[self.diff_index]
            self.total_down               = [0.]*self.obs.nbins[self.diff_index]
            self.total_syst_up_relative   = [0.]*self.obs.nbins[self.diff_index]
            self.total_syst_down_relative = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_up_relative   = [0.]*self.obs.nbins[self.diff_index]
            self.total_stat_down_relative = [0.]*self.obs.nbins[self.diff_index]
            self.total_up_relative        = [0.]*self.obs.nbins[self.diff_index]
            self.total_down_relative      = [0.]*self.obs.nbins[self.diff_index]
	   

    def add_uncertainty(self, name, hist):

        added = False
        for i in self.uncertainties:
            if i.name == strip_name(name):
                i.add(name=name, hist=hist)
		self.added_sys.append(strip_name(name))
                added = True
        if not added:
            print "ERROR: Couldn't find this systematic "
            for i in self.uncertainties:
                print "Stored Uncertainty Name:",i.name,"this new uncertiany name: ",strip_name(name)

            raw_input("WAIT")

    def add_nominal(self, hist):

        self.nominal = get_list(hist)
	self.nominal_hist = hist.Clone();

    def add_data(self, hist, normalise = True) :

        self.data    = get_list(hist)
        for i in range(len(self.total_stat_up)):
            self.total_stat_up[i]   = (self.total_stat_up[i]**2   + hist.GetBinError(i+1)**2)**0.5
            self.total_stat_down[i] = (self.total_stat_down[i]**2 + hist.GetBinError(i+1)**2)**0.5              
       	    if normalise:
                if not hist.GetBinContent(i) == 0:
                    stat_error = 100.*(hist.GetBinError(i)/hist.GetBinContent(i))
                    self.stat_uncertainty[i] = stat_error
            else:
                   stat_error = hist.GetBinError(i)
                   self.stat_uncertainty[i] = stat_error


    def add_prediction(self, hist, name):

        self.predictions.append([get_list(hist), name])

    def calculate_group_totals(self, output=True):
	if config.QUIET:
	    output = False

        ###-- When this is called, all the uncertainties registered are added to their proper groups --###

        for group in self.groups:
            group.reset()

            for uncertainty in self.uncertainties:
                if group.group == uncertainty.group and uncertainty.add_to_total: 
                    group.add_uncertainty(uncertainty=uncertainty)

		#if (uncertainty.name in self.added_sys):
		    group.calculate_relative_total(self.nominal)

        for group in self.groups:
            if output:
                group.print_info(self.nominal)

            group_up   = group.total_up
            group_down = group.total_down

            for i in range(len(group_up)):
                self.total_syst_up[i]   = (self.total_syst_up[i]**2   + group_up[i]**2)**0.5
                self.total_syst_down[i] = (self.total_syst_down[i]**2 + group_down[i]**2)**0.5  
		if not config.QUIET:
		    print "Current total relative sys for bin", i, round(100*self.total_syst_up[i]/self.nominal[i],2)

        for i in range(len(self.total_up)):
            self.total_up[i]        = (self.total_syst_up[i]**2   + ((self.nominal[i]/self.data[i])*self.total_stat_up[i])**2)**0.5
            self.total_down[i]      = (self.total_syst_down[i]**2 + ((self.nominal[i]/self.data[i])*self.total_stat_down[i])**2)**0.5  

        if output:
	    print ""
            print "------------------------------------ SUMMARY ------------------------------------"
            print "    Total Systematic:"
            print "        UP  :",self.total_syst_up
            print "        DOWN:",self.total_syst_down        
            print "    Total Statistics:"
            print "        UP  :",self.total_stat_up
            print "        DOWN:",self.total_stat_down                
            print "    Total:"
            print "        UP  :",self.total_up
            print "        DOWN:",self.total_down   
            print " "
        for i in range(len(self.total_up)):
            self.total_syst_up_relative[i]   = round(100.*self.total_syst_up[i]/self.nominal[i],2)
            self.total_syst_down_relative[i] = round(100.*self.total_syst_down[i]/self.nominal[i]                       ,2)
            self.total_stat_up_relative[i]   = round(100.*self.total_stat_up[i]/self.data[i],2)
            self.total_stat_down_relative[i] = round(100.*self.total_stat_down[i]/self.data[i]                                   ,2)
            self.total_up_relative[i]        = round(100.*self.total_up[i]/self.nominal[i],2)
            self.total_down_relative[i]      = round(100.*self.total_down[i]/self.nominal[i]           ,2)

        if output:
            print "    Total Relative Systematic:"
            print "        UP  :",self.total_syst_up_relative
            print "        DOWN:",self.total_syst_down_relative 
            print "    Total Relative Statistics:"
            print "        UP  :",self.total_stat_up_relative
            print "        DOWN:",self.total_stat_down_relative         
            print "    Total Relative:"
            print "        UP  :",self.total_up_relative
            print "        DOWN:",self.total_down_relative
            print "---------------------------------------------------------------------------------"

    def get_group(self, name):
	for i in self.groups:
            if name == i.name:
                return i
#        for i in self.groups:
#	    print i , name, i.name
	     #if name == i.name:
#            if (self.obs.name+"_"+name) == i.name:
#		print "condition", name
#		print i
#                return i

#	for i in range(0, len(self.groups)):
		#print "BEFORE", self.groups[i].group, self.groups[i].name
#		if self.groups[i].group == name:
		#   print  self.groups[i], name
		#   print type(i) , type (self.groups[i])
#		   return copy(self.groups[i])

    def get_scaled_stat(self):
	print "stat", len(self.total_stat_up)
        values = []
        for i in xrange(len(self.total_stat_up)):
            values.append(100.*self.total_stat_up[i]/self.data[i])
	print "return stat", len(values)
        return values

    def get_scaled_stat_down(self):
        print "stat", len(self.total_stat_up)
        values = []
        for i in xrange(len(self.total_stat_down)):
            values.append(100.*self.total_stat_down[i]/self.data[i])
        print "return stat", len(values)
        return values

    def get_stat_rel(self):
        values = []
        for i in xrange(len(self.total_stat_up_relative)):
            values.append(self.total_stat_up_relative[i])
        return values

    def get_stat_down_rel(self):
        values = []
        for i in xrange(len(self.total_stat_down_relative)):
            values.append(self.total_stat_down_relative[i])
        return values
   
    def get_stat(self):
        values = []
        for i in xrange(len(self.total_stat_up)):
            values.append(self.total_stat_up[i])
        return values

    def GetStatHist(self):
	new_hist = TH1D()
        for i in range(len(self.nominal)):
            new_hist.SetBinContent(i, self.stat_uncertainty[i])
        return new_hist

    def GetSystUpHist(self):
	new_hist = TH1D()
        for i in range(len(self.nominal)):
            new_hist.SetBinContent(i, self.total_syst_up[i])

        return new_hist

    def GetSystDownHist(self):

	new_hist = TH1D()
        for i in range(len(self.nominal)):
            new_hist.SetBinContent(i, self.total_syst_down[i])

        return new_hist

    def GetTotalUpHist(self):
	new_hist = TH1D()
        for i in range(len(self.nominal)):
            new_hist.SetBinContent(i, self.total_up[i])
	print "return", type(new_hist)
	new_hist.SetDirectory(gROOT)
	new_hist.Draw()
        return new_hist

    def GetTotalDownHist(self):

        new_hist = TH1D()

        for i in range(len(self.nominal)):
            new_hist.SetBinContent(i, self.total_down[i])
	new_hist.SetDirectory(gROOT)
        return new_hist


    def get_scaled_syst_up(self):

        values = []
        for i in range(len(self.total_syst_up)):
            values.append(100.*self.total_syst_up[i]/self.data[i])
        return values

    def get_scaled_syst_down(self):

        values = []
        for i in range(len(self.total_syst_down)):
            values.append(100.*self.total_syst_down[i]/self.data[i])
        return values

    def get_syst_up_rel(self):

        values = []
        for i in range(len(self.total_syst_up_relative)):
            values.append(self.total_syst_up_relative[i])
        return values

    def get_syst_down_rel(self):

        values = []
        for i in range(len(self.total_syst_down_relative)):
            values.append(self.total_syst_down_relative[i])
        return values


    def get_syst_up(self):

        values = []
        for i in range(len(self.total_syst_up)):
            values.append(self.total_syst_up[i])
        return values

    def get_syst_down(self):

        values = []
        for i in range(len(self.total_syst_down)):
            values.append(self.total_syst_down[i])
        return values

    def get_tot_up_rel(self):

        values = []
        for i in range(len(self.total_up_relative)):
            values.append(self.total_up_relative[i])
        return values

    def get_tot_down_rel(self):

        values = []
        for i in range(len(self.total_down_relative)):
            values.append(self.total_down_relative[i])
        return values

    def get_tot_up(self):

        values = []
        for i in range(len(self.total_up)):
            values.append(self.total_up[i])
        return values

    def get_tot_down(self):

        values = []
        for i in range(len(self.total_down)):
            values.append(self.total_down[i])
        return values

    def get_scaled_tot_up(self):

        values = []
        for i in range(len(self.total_up)):
            values.append(100.*self.total_up[i]/self.data[i])
        return values

    def get_scaled_tot_down(self):

        values = []
        for i in range(len(self.total_down)):
            values.append(100.*self.total_down[i]/self.data[i])
        return values

    def write_header(self, output_tex_file):
	h_unfolded= TH1D(self.obs.name, self.obs.name , self.obs.nbins, self.obs.bins )
        """ Common functon to write out the header to a LaTeX table """

        ###-- Title line for the table: Source & \multicolumn{ n }{c}{ Systematic uncertainty (%)}
        #title_string = "Source & \\multicolumn{"+str(len(self.data))+"}{c}{ Systematic uncertainty (\%) } \\\\ \n"
	title_string = "Source & \\multicolumn{"+str(self.obs.nbins)+"}{c}{ systematic uncertainty (\%) } \\\\\n"
        table_string = "\\begin{tabular}{l c "
        ###-- Header line that describes the binning: "p_{\text{T}}(t) [GeV] &  0 -- 70  &  70 -- 150  &  150 -- 250 & 250 -- 400 & 400 -- 2250 \\"
        header_line = self.obs.mpl_xaxis
	for i in range(0, self.obs.nbins):
		table_string = table_string + " c "
        	#if self.obs.double_differential:
            	#	header_line = self.obs.latex_table_header[self.diff_index]
       		#else:
           	# header_line = self.obs.latex_table_header
	        header_line = header_line  + " & " + str(h_unfolded.GetXaxis().GetBinLowEdge(i+1)) + " - " + str(h_unfolded.GetXaxis().GetBinUpEdge(i+1))
	#	print "HEADER", header_line

        ###-- Line to setup number of columns:  \begin{tabular}{l c c ... n}
       # table_string = "\\begin{tabular}{l "
       # for i in range(len(self.data)):
       #     table_string = table_string + " c "
       # table_string = table_string + "}\n"
	variable_type = "absolute"
        if self.normalise:
            variable_type = "normalised"

	table_string = table_string + "}\n"
        ###-- Write to file -- ###
	header_line = header_line + "\\\\\n"
        output_tex_file.write("\\begin{table}\n")
        output_tex_file.write("\\scriptsize\n")
	output_tex_file.write("\\centering\n")
	output_tex_file.write("\\caption{Summary of the sources of uncertainty on the "+variable_type+" differential cross section for "+self.obs.mpl+" at parton level, presented as a percentage of the measured cross section in each bin in the e#mu channel. Entries of 0.0 are uncertainties that are less than 0.005 in magnitude. Any asymmetric systematic uncertainties have been symmetrised.}\n")
	output_tex_file.write("\\scalebox{0.8}{\n")
#	if channel == "sinlepton" and self.obs.name == "ph_pt": 
#		output_tex_file.write("\\begin{adjustbox}{angle=270}\n")
#		output_tex_file.write("\\scalebox{0.6}{\n")
#	if channel == "dilepton": output_tex_file.write("\\scalebox{0.6}{\n")
#	if channel == "sinlepton" and (self.obs.name == "ph_eta" or self.obs.name == "dR_lep_ph" ): output_tex_file.write("\\scalebox{0.6}{\n")
#        output_tex_file.write("\\centering\n")
        output_tex_file.write(table_string)
        output_tex_file.write("\\hline \n")
        output_tex_file.write(header_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write(title_string)
        output_tex_file.write("\\hline \n")

        return

    def draw_summary_plot(self, path="./"):
	gROOT.SetBatch(True)
    	AtlasStyle = al.atlasStyle()
    	AtlasStyle.SetErrorX(0.5)
    	AtlasStyle.SetEndErrorSize( 0 )
    	AtlasStyle.SetPadTopMargin(    0.05)
    	AtlasStyle.SetPadRightMargin(  0.05)
    	AtlasStyle.SetPadBottomMargin( 0.20)
    	AtlasStyle.SetPadLeftMargin(   0.15)
    	gROOT.SetStyle("ATLAS")
    	gROOT.ForceStyle()

    	text_size = 30
	
	TH1.SetDefaultSumw2()

	variable = self.obs.name

	nominal = self.nominal_hist.Clone()

	nominal.Divide(nominal)
    	nominal.SetMarkerSize(0)
    	for i in range(1, nominal.GetNbinsX() + 1):
    	    nominal.SetBinContent(i, 0)
    	    nominal.SetBinError(i, 0.000001)

	systematics = []
	systematics_up   = []
    	systematics_down = []
    	
    	for i in self.groups:

	    hist_up = nominal.Clone(id_generator())
	    hist_down = nominal.Clone(id_generator())

	    for entry in range(1, hist_up.GetNbinsX()+1):
		hist_up.SetBinContent(entry, i.total_up_relative[entry-1]/100.)
		hist_down.SetBinContent(entry, -1*i.total_down_relative[entry-1]/100.)            
                hist_up.SetBinError(entry, 0.0001)
                hist_down.SetBinError(entry, 0.0001)            

	    hist_up.SetLineColor(int(i.color))
            hist_down.SetLineColor(int(i.color))

            hist_up.SetMarkerColor(int(i.color))
            hist_down.SetMarkerColor(int(i.color))

            hist_up.SetMarkerSize(0)
            hist_down.SetMarkerSize(0)                

            hist_up.SetLineWidth(2)
            hist_down.SetLineWidth(2)

	    hist_up.SetLineStyle(int(i.line_style))
	    hist_down.SetLineStyle(int(i.line_style))

	    systematics.append(i.latex_name)
            systematics_up.append(hist_up)
            systematics_down.append(hist_down)

	stat_up = nominal.Clone(id_generator())
	stat_down = nominal.Clone(id_generator())
	for entry in range(1, stat_up.GetNbinsX()+1):
	    stat_up.SetBinContent(entry, self.total_stat_up_relative[entry-1]/100.)
	    stat_down.SetBinContent(entry, -1*self.total_stat_up_relative[entry-1]/100.)
	syst_up = nominal.Clone(id_generator())
	syst_down = nominal.Clone(id_generator())
	for entry in range(1, stat_up.GetNbinsX()+1):
	    syst_up.SetBinContent(entry, self.total_up_relative[entry-1]/100.)
	    syst_down.SetBinContent(entry, -1*self.total_down_relative[entry-1]/100.)

	stat_up.SetMarkerSize(0.000001)
	stat_down.SetMarkerSize(0.000001)
	syst_up.SetMarkerSize(0.000001)
	syst_down.SetMarkerSize(0.000001)

	tX = []
        tY = []
        x_values_up = []
        x_values_down = []
        y_values_up = []
        y_values_down = []
        y_values_stat_up = []
        y_values_stat_down = []

	tNbins =  nominal.GetNbinsX()
        gr =  TGraphAsymmErrors(tNbins)
        gr_stat =  TGraphAsymmErrors(tNbins)
	gr.SetFillColor(kGray)
	gr_stat.SetFillColor(kGray+1)
	gr.SetMarkerSize(0.000001)
	gr_stat.SetMarkerSize(0.000001)

        for  iBin in xrange(tNbins):
                tHistBin=iBin+1

		tX.append(nominal.GetXaxis().GetBinCenter(tHistBin))
                tY.append(0)
                x_values_up.append(nominal.GetXaxis().GetBinUpEdge(tHistBin))
                x_values_down.append(tX[iBin]-nominal.GetXaxis().GetBinLowEdge(tHistBin))

                y_values_up.append(self.total_up_relative[iBin]/100.)
                y_values_down.append(-1*self.total_down_relative[iBin]/100.)
                y_values_stat_up.append(self.total_stat_up_relative[iBin]/100.)
                y_values_stat_down.append(-1*self.total_stat_down_relative[iBin]/100.)

        for  i in xrange(tNbins):
                gr.SetPoint(i, tX[i], tY[i])
                gr.SetPointError(i, x_values_down[i], x_values_down[i], -1*y_values_down[i], y_values_up[i])
                gr_stat.SetPoint(i, tX[i], tY[i])
                gr_stat.SetPointError(i, x_values_down[i], x_values_down[i], -1*y_values_stat_down[i], y_values_stat_up[i])

	multi_graph_main    = TMultiGraph()
        multi_graph_main.Add(gr)
        multi_graph_main.Add(gr_stat)

	###-- Setup axis lables for the plots --###
    	title_x = self.obs.latex_name_axis
    	title_y = self.obs.cross_section_name
    	if self.normalise:
    	    title_y = "#frac{1}{#sigma} #cdot " + title_y

    	###-- Setup canvas and pads --###
    	width  = 600
    	height = 450

    	c1 = TCanvas("canvas" + variable + id_generator(), "", width, height)

#    	lumi_string = "#sqrt{s} = 13 TeV, 36.1 fb^{-1}"
#    	lumi_string = "#sqrt{s} = 13 TeV, 140.5 fb^{-1}"
    	lumi_string = "#sqrt{s} = 13 TeV, 139 fb^{-1}"
    	legend_title = "Fiducial phase-space"      

    	#legend = TLegend(0.18, 0.75, 0.3, 0.93) ### Top Left configuration
    	legend = TLegend(0.16, 0.23, 0.92, 0.36) ### Bottom Left configuration    
	legend.SetNColumns(2)
    	legend.SetFillColor(0)
    	legend.SetLineColor(0)
    	legend.SetTextSize(0.05)

    	#for counter in range(0, len(systematics_up) + 1):
    	for counter in range(0, len(systematics_up)):        
    	    legend.AddEntry(systematics_up[counter], systematics[counter], "L")

    	#legend2 = TLegend(0.35, 0.23, 0.55, 0.30)
    	legend2 = TLegend(0.18, 0.72, 0.650, 0.78)    
	legend2.SetNColumns(2)
    	legend2.SetFillColor(0)
    	legend2.SetLineColor(0)
    	legend2.SetTextSize(0.04)
	gr_stat.SetLineColor(0)
	gr.SetLineColor(0)
    	legend2.AddEntry(gr_stat, "Stat.", "FE")
    	legend2.AddEntry(gr, "Stat. #oplus Syst.", "FE")

        multi_graph_main.Draw("A E2 P")
    	multi_graph_main.GetYaxis().SetTitle("Fractional uncertainty size")
    	multi_graph_main.GetXaxis().SetTitle(title_x)
        multi_graph_main.GetXaxis().SetTitleSize(0.05)
        multi_graph_main.GetYaxis().SetTitleSize(0.05)
#        multi_graph_main.GetXaxis().SetTitleFontSize(0.14)
    	multi_graph_main.GetXaxis().SetTitleOffset(1.1)
    	multi_graph_main.GetYaxis().SetTitleOffset(1.0)
#    	multi_graph_main.GetXaxis().SetLabelOffset(0.02)
        multi_graph_main.GetXaxis().SetLabelSize(0.055)
        multi_graph_main.GetYaxis().SetLabelSize(0.055)

	if channel == "dilepton" and self.obs.name == "ph_eta":
	   multi_graph_main.GetYaxis().SetRangeUser(-0.3,0.4)
	elif channel == "dilepton" and self.obs.name == "ph_pt":
	   multi_graph_main.GetYaxis().SetRangeUser(-0.5,0.6)
	elif channel == "dilepton" and self.obs.name == "dR_lep_ph":
	   multi_graph_main.GetYaxis().SetRangeUser(-0.7,0.8)
	elif channel == "dilepton" and self.obs.name == "dPhi_lep":
	   multi_graph_main.GetYaxis().SetRangeUser(-0.45,0.55)
	elif channel == "dilepton" and self.obs.name == "dEta_lep":
	   multi_graph_main.GetYaxis().SetRangeUser(-0.45,0.55)
        if (self.obs.name == "ph_pt"): multi_graph_main.GetXaxis().SetLimits(20, 300)
#        if (self.obs.name == "ph_pt"): multi_graph_main.GetXaxis().SetLimits(20, 200)
	if (self.obs.name == "ph_eta"): multi_graph_main.GetXaxis().SetLimits(0, 2.37)
#	if (self.obs.name == "dR_lep_ph"): multi_graph_main.GetXaxis().SetLimits(1, 6.0)
#	if (self.obs.name == "dR_lep_ph"): multi_graph_main.GetXaxis().SetLimits(1, 3.4)
#	if (self.obs.name == "dR_lep_ph"): multi_graph_main.GetXaxis().SetLimits(1, 4.0)
	if (self.obs.name == "dR_lep_ph"): multi_graph_main.GetXaxis().SetLimits(0.4, 5.0)
#	if (self.obs.name == "dEta_lep"): multi_graph_main.GetXaxis().SetLimits(0, 2.5)
#	if (self.obs.name == "dEta_lep"): multi_graph_main.GetXaxis().SetLimits(0, 4.5)
	if (self.obs.name == "dEta_lep"): multi_graph_main.GetXaxis().SetLimits(0, 5.0)
	if (self.obs.name == "dPhi_lep"): multi_graph_main.GetXaxis().SetLimits(0, 3.14)
#	if (self.obs.name == "dPhi_lep"): multi_graph_main.GetXaxis().SetLimits(0, 3.2)
        multi_graph_main.Draw("A E2 P same")
	c1.Update()
#################################################################
        # Draw ticks of axes (in main pad) over drawn histograms/error bars
        gPad.RedrawAxis("g")
#################################################################

    	for counter in range(0, len(systematics_up)):        
    	    systematics_up[counter].Draw("LP SAME")
    	    systematics_down[counter].Draw("LP SAME")   

    	legend.Draw("SAME")
    	legend2.Draw("SAME")

#    	c1.RedrawAxis()

#    	lumi_string = "#sqrt{s} = 13 TeV, 36.1 fb^{-1}"
#    	lumi_string = "#sqrt{s} = 13 TeV, 140.5 fb^{-1}"
    	lumi_string = "#sqrt{s} = 13 TeV, 139 fb^{-1}"
#    	al.make_ATLAS_label(  0.18, 0.87,  1, c1, 0.05, "Preliminary")
    	al.make_ATLAS_label(  0.18, 0.87,  1, c1, 0.05, "Internal")
    	#make_ATLAS_label(  0.20, 0.87,  1, c1, 0.04, "Preliminary")
    	al.make_ATLAS_string( 0.18, 0.81, lumi_string, 0.05)

    	if self.normalise:
    	    text_box = "Normalised cross-section"
    	else:
    	    text_box = "Absolute cross-section"
    	#make_ATLAS_string( 0.60, 0.87, text_box, 0.035)
    	al.make_ATLAS_string( 0.55, 0.87, text_box, 0.05)    
	if channel == "sinlepton":
    		text_box = "Single lepton"
    	else:
#    		text_box = "Dilepton"
    		text_box = "e#mu"
    	al.make_ATLAS_string( 0.55, 0.81, text_box, 0.05)    

    	c1.cd()
        name = path + "/sysplot_" + self.obs.name +"_"+channel
    	if self.normalise:
    	    name = name +  "_normalised"
    	    
    	c1.Print(name+".pdf")       
    	c1.Print(name+".eps")       
    	c1.Print(name+".C")       

    def draw_summary_table(self, decimal_places=2, path="./"):
	h_unfolded= TH1D("h", "h", self.obs.nbins, self.obs.bins )
        ###-- Open output text file --###
        file_name = self.obs.name

        if self.diff_index > -1:
            file_name = self.obs.name_differential[self.diff_index]

        if self.truth_level == "parton":
            file_name = file_name + "_parton"
        elif self.truth_level == "particle":
            file_name = file_name + "_particle"
        else:
            file_name = file_name + "_unknown_truth_level_"

        if self.normalise:
            file_name = file_name + "_normalised"
        else:
            file_name = file_name + "_absolute"

        output_tex_file_name = path + "/systematics_" + str(file_name) +"_"+channel+"_"+str(n_iter)+"itr.tex"
        output_tex_file      = open(output_tex_file_name, 'w')

        ###-- Write out the header --###
        self.write_header(output_tex_file=output_tex_file)

        ###-- Write out the individual groups --###
        for i in self.groups:
            output_tex_file.write(i.get_latex_line(dp = decimal_places))

        ###-- Write out the totals --###
        output_tex_file.write("\\hline \n")

        syst_line  = "Total systematics  "
        stat_line  = "Data statistics    "
        total_line = "Total uncertainty  "

        for i in range(len(self.data)):

            temp, syst_up    = pdgRound(1.0, self.total_syst_up_relative[i])
            temp, syst_down  = pdgRound(1.0, self.total_syst_down_relative[i])
            temp, stat       = pdgRound(1.0, self.total_stat_up_relative[i])
            temp, total_up   = pdgRound(1.0, self.total_up_relative[i])  
            temp, total_down = pdgRound(1.0, self.total_down_relative[i])

	    syst_line  = syst_line  + " & " + "$\\pm"     + str(syst_up) + "$"
            stat_line  = stat_line  + " & " + "$\\pm" + str(stat)     + "$"
            total_line = total_line + " & " + "$\\pm"     + str(total_up) + "$"

      #      syst_line  = syst_line  + " & " + "+"     + str(syst_up)  + " -" + str(syst_down)
      #      stat_line  = stat_line  + " & " + "$\\pm" + str(stat)     + "$"
      #      total_line = total_line + " & " + "+"     + str(total_up) + " -" + str(total_down)

        syst_line  = syst_line  + "\\\\ \n"
        stat_line  = stat_line  + "\\\\ \n"
        total_line = total_line + "\\\\ \n"
        
        output_tex_file.write(syst_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write(stat_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write(total_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write("\\end{tabular}\n")

        variable_type = "absolute"
        if self.normalise:
            variable_type = "normalised"

        truth_level = "parton"
        if self.truth_level == "particle":
            truth_level = "particle"

        latex_name = self.obs.latex_name
        if not self.diff_index == -1:
            latex_name = self.obs.latex_name[self.diff_index]
            
       # output_tex_file.write("\\caption{Summary of the sources of uncertainty on the "+variable_type+" differential cross section for "+self.obs.mpl+" at "+truth_level+" level, presented as a percentage of the measured cross section in each bin in the "+channel_name+" channel. Entries of 0.0 are uncertainties that are less than 0.005 in magnitude. Any asymmetric systematic uncertainties have been symmetrised.}\n")
        output_tex_file.write("\\label{tab:syst_small_" + file_name + "_" + channel + "}\n")
	output_tex_file.write("}\n")
#	if channel == "sinlepton" and self.obs.name == "ph_pt":
#		output_tex_file.write("\\end{adjustbox}\n")
        output_tex_file.write("\\end{table}\n")
        output_tex_file.close()

    def draw_full_table(self, decimal_places=2, path="./"):

        ###-- Make the full table --###
        ###-- Open output text file --###
        file_name = self.obs.name

        if self.diff_index > -1:
            file_name = self.obs.name_differential[self.diff_index]

        if self.truth_level == "parton":
            file_name = file_name + "_parton"
        elif self.truth_level == "particle":
            file_name = file_name + "_particle"
        else:
            file_name = file_name + "_unknown_truth_level_"

        if self.normalise:
            file_name = file_name + "_normalised"
        else:
            file_name = file_name + "_absolute"

        output_tex_file_name = path + "/full_systematics_" + str(file_name) +"_"+channel+"_"+str(n_iter)+"itr.tex"
        output_tex_file      = open(output_tex_file_name, 'w')

        ###-- Write out the header --###
        self.write_header(output_tex_file=output_tex_file)

        ###-- Write out the individual groups --###
        for i in self.uncertainties:
            output_tex_file.write(i.get_latex_line(dp = decimal_places))

        ###-- Write out the totals --###
        output_tex_file.write("\\hline \n")

        syst_line  = "Total systematics  "
        stat_line  = "Data statistics    "
        total_line = "Total uncertainty  "

        for i in range(len(self.data)):

            temp, syst_up    = pdgRound(1.0, self.total_syst_up_relative[i])
            temp, syst_down  = pdgRound(1.0, self.total_syst_down_relative[i])
            temp, stat       = pdgRound(1.0, self.total_stat_up_relative[i])
            temp, total_up   = pdgRound(1.0, self.total_up_relative[i])  
            temp, total_down = pdgRound(1.0, self.total_down_relative[i])

            syst_line  = syst_line  + " & " + "$\\pm"     + str(syst_up) +  "$"
            stat_line  = stat_line  + " & " + "$\\pm" + str(stat)     + "$"
            total_line = total_line + " & " + "$\\pm"     + str(total_up) + "$"

        syst_line  = syst_line  + "\\\\ \n"
        stat_line  = stat_line  + "\\\\ \n"
        total_line = total_line + "\\\\ \n"
        
        output_tex_file.write(syst_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write(stat_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write(total_line)
        output_tex_file.write("\\hline \n")
        output_tex_file.write("\\end{tabular}\n")

        variable_type = "absolute"
        if self.normalise:
            variable_type = "normalised"

        truth_level = "parton"
        if self.truth_level == "particle":
            truth_level = "particle"

        latex_name = self.obs.latex_name
        if not self.diff_index == -1:
            latex_name = self.obs.latex_name[self.diff_index]
            
       # output_tex_file.write("\\caption{Full list of the sources of uncertainty on the "+variable_type+" differential cross section for "+self.obs.mpl+" at "+truth_level+" level, presented as a percentage of the measured cross section in each bin in the "+channel_name+" channel. Entries of 0.0 are uncertainties that are less than 0.005 in magnitude.}\n")
	if channel == "sinlepton" and self.obs.name == "ph_eta": output_tex_file.write("}\n")
        if channel == "dilepton": output_tex_file.write("}\n")
        output_tex_file.write("\\label{tab:syst_full_" + file_name + "}\n")
	output_tex_file.write("}\n")
	if channel == "sinlepton" and self.obs.name == "ph_pt":
		output_tex_file.write("\\end{adjustbox}\n")
        output_tex_file.write("\\end{table}\n")
        output_tex_file.close()

    def get_covariance_matrix(self):

        ###-- Go through all the systematic uncertainties and construct the covariance matrix --###

        import numpy as np

        covariance_matrix = np.matrix([[0.0]*len(self.total_up)]*len(self.total_up))

        ###-- Add the statistical covariance matrix from the unfolding --###

        ###-- Now add the uncertainties --###
        for i in self.uncertainties:
            covariance_matrix = covariance_matrix + i.get_covariance_matrix()

        return covariance_matrix


    def make_chi2_table(self):

        ###-- Caculate the full Chi2 tables --###
        import numpy as np
	import scipy
        from scipy.stats import chisqprob

	covariance_matrix = self.get_covariance_matrix()
	covariance_matrix = covariance_matrix.getI()
        print covariance_matrix
        print self.name

        for i in self.predictions:

            data   = np.matrix(self.data)
            theory = i[0]

            data = data - theory
            chi2 = data*covariance_matrix*data.T
            pvalue = chisqprob(chi2.item(0), len(self.data))
            print i[1]," & ",round(chi2,2),"/",len(self.data),"& ",round(pvalue, 4)

        raw_input("WAIT")


    #def get_group():

        ###-- Retrieve an uncertainty group for plotting purposes --###

    #def get_stat_uncertainty():

        ###-- Retrieve the stat uncertainty --###

    #def get_syst_uncertainty():

        ###-- Retrieve the total systematic uncertainty --###











    
    


