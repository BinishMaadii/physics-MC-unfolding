"""
usage: python unfold_results_new.py do_systematics do_particle obs: ph_pt
"""
### the script is mainly to compare the shifted unfolded results form myunfol.py to the nominal one, scale to the lumi, bin width, and then svae the results in output file for plotting 

from ROOT import *
from array import array
from uncertainty_handler import *
import copy
from copy import copy, deepcopy
import unfold_config as config
from unfold_config import *
import unfold_helper as uh
import atlas_labels_13 as al
import json
import os
import sys
import math
import numpy as np

###-- Setup the ATLAS style for plotting --###
al.atlasStyle()
gROOT.SetStyle("ATLAS")
gROOT.ForceStyle()
al.set_palette("green",99)
TH1.SetDefaultSumw2(True)

prefit = PREFIT

###-- Config options (can be overwritten by args) --###
observables    = config.OBSERVABLES
systematics    = config.LIST_OF_SYSTEMATICS
lumi           = config.LUMINOSITY
do_systematics = False
debug          = False
channel        = CHANNELS
arguments      = sys.argv
n_iter = config.NUMBER_OF_ITERATIONS
normalised = config.normalise

###-- Override default observables --###
if "obs:" in str(arguments):
    observables = []
    use_string = False
    for i in arguments:
        if use_string:
            observables.append(config.get_observable(i))
            print "generate_unfolding_input: Adding observable ",str(i)                
        if i == "obs:":
            use_string = True ###-- Everything after this point is an observable to unclude --###

##-- Flags for program behaviour --###
do_parton = False
do_particle = False
do_systematics = False
#normalise=True

if "do_parton" in str(arguments):
    do_parton = True
if "do_particle" in str(arguments):
    do_particle = True
if not (do_parton or do_particle):
    print "ERROR: You must specify at least one truth level to make migration matrices!"
    print "       An format should be:"
    print "       > python unfold.py do_parton do_particle obs: top_pt"

if "do_systematics" in str(arguments):
    do_systematics = True
    systematics    = config.LIST_OF_SYSTEMATICS

def format_histogram(hist, lumi, normalise, diff_index=-1):

    """ Function to turn a histogram of entries into a histogram of cross-seciton """

    hist.Scale(1./lumi)

    if diff_index > -1:
        new_hist = TH1D(hist.GetName() + "diff_index_" + str(diff_index), "", obs.nbins[diff_index], obs.bins[diff_index])

        bins = obs.get_bin_range(diff_index)
        bins[0] = bins[0]+1
        bins[1] = bins[1]+1

        for i in range(1, hist.GetNbinsX()+1):
            if i in range(bins[0], bins[1]):
                new_hist.SetBinContent(i, hist.GetBinContent(i))
                new_hist.SetBinError(i, hist.GetBinError(i))

        hist = new_hist

    if normalise:
        if hist.Integral() == 0.0:
            print "unfold_results.py: Error, histogram integral is 0, can't normalised."
        else:
            hist.Scale(1./hist.Integral())

    uh.divide_by_bin_width(hist, 1.)
    return hist

def zero_check(hist):

    """ remove zero entries from histograms """

    for i in range(1, hist.GetNbinsX()+1):
        if abs(hist.GetBinContent(i)) < 1e-14:
            if hist.GetBinContent(i)>0:
                hist.SetBinContent(i, 1e-15)
            else:
                hist.SetBinContent(i, -1e-15)

def GetResults(obs, input_file, truth_level, normalise, diff_index):

    """ Function to make tables and plots from unfolding results """

    variable = obs.name + "_" + truth_level
    latex_variable = obs.latex_name

    if obs.double_differential:
        variable = obs.name_differential[diff_index] + "_" + truth_level

    if normalised:
        variable = variable + "_normalised"

    ###-- Setup the uncertainties handler --###
    syst_handler = UncertaintyHandler(observable=obs, name=variable, truth_level=truth_level, normalise=normalise, diff_index=diff_index)

    if not QUIET:
	print "Unfold Results: Running data"
        
    data_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_data").Clone(uh.id_generator())
    data_histogram = format_histogram(hist=data_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    syst_handler.add_data(data_histogram.Clone(id_generator()))
    uh.generate_json(obs.name, "nominal", data_histogram, data_histogram, data_histogram, "./Results_Step2/JSON/")
    uh.generate_result_json(obs.name, "result",        data_histogram,         file_path = "./Results_Step2/JSON/")

    if not QUIET:
	print "Unfold Results: Running nominal Full Simulation"
    nominal_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_nominal_Wty").Clone(uh.id_generator())
    nominal_histogram = format_histogram(hist=nominal_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    syst_handler.add_nominal(nominal_histogram.Clone(id_generator()))
    uh.generate_json(obs.name, "nominal_tty_nominal_Wty", nominal_histogram, nominal_histogram, nominal_histogram, "./Results_Step2/JSON/")
    isnormed = ""
    if normalised:
         isnormed = "normalised_"
    out = TFile("./Results_Step2/" + obs.name + "_" + isnormed + "uncertainties_" + channel + "_"+str(n_iter)+"itr"+".root", "RECREATE")
    print "Results saved to"
    print out
    data_histogram.SetName("data_unfolded")
    nominal_histogram.SetName("nominal_asimov") # unfolded nominal_asimov
#    h_stat_rel.SetName("stat_rel")
#    h_syst_up_rel.SetName("syst_up_rel")
#    h_syst_down_rel.SetName("syst_down_rel")
#    h_tot_up_rel.SetName("tot_up_rel")
#    h_tot_down_rel.SetName("tot_down_rel")
    data_histogram.Write()
    nominal_histogram.Write()
#    nominal_tty_nominal_Wty.Write()            # truth-level nominal_tty_nominal_Wty
#    Herwig7_tty_Herwig7_Wty.Write()            # truth-level Herwig7_tty_Herwig7_Wty
#    h_stat_rel.Write()
#    h_syst_up_rel.Write()
#    h_syst_down_rel.Write()
#    h_tot_up_rel.Write()
#    h_tot_down_rel.Write()
'''
    if not QUIET:
	print "Unfold Results: Running AFII_tty_nominal_Wty"
    nominal_tty_AFII_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_AFII_tty_nominal_Wty").Clone(uh.id_generator())
    nominal_tty_AFII_histogram = format_histogram(hist=nominal_tty_AFII_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    syst_handler.add_nominal(nominal_tty_AFII_histogram.Clone(id_generator()))
    uh.generate_json(obs.name, "AFII_tty_nominal_Wty", nominal_tty_AFII_histogram, nominal_tty_AFII_histogram, nominal_tty_AFII_histogram, "./Results_Step2/JSON/")
#######################################################################
    ### Herwig7_tty_nominal_Wty variation ###
    if not QUIET:
	print "Unfold Results: Running Herwig7_tty_nominal_Wty"
    psup_tty_systematic_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Herwig7_tty_nominal_Wty").Clone(uh.id_generator())
    psup_tty_systematic_histogram = format_histogram(hist=psup_tty_systematic_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    psup_tty_systematic_histogram.Add(nominal_tty_AFII_histogram, -1)     
    zero_check(psup_tty_systematic_histogram)            
    syst_handler.add_uncertainty(name="Herwig7_Up_tty_nominal_Wty", hist=psup_tty_systematic_histogram)            
    psdn_tty_systematic_histogram = psup_tty_systematic_histogram.Clone()
    psdn_tty_systematic_histogram.Scale(-1.)
    zero_check(psdn_tty_systematic_histogram)            
    syst_handler.add_uncertainty(name="Herwig7_Down_tty_nominal_Wty", hist=psdn_tty_systematic_histogram) 
###################################################################
#######################################################################
    ### var3c_tty_nominal_Wty variation ###
    if not QUIET:
	print "Unfold Results: Running var3c_tty_nominal_Wty"
    tty_rad_up_systematic_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_var3c_Dn_tty_nominal_Wty").Clone(uh.id_generator())
    tty_rad_up_systematic_histogram = format_histogram(hist=tty_rad_up_systematic_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    tty_rad_up_systematic_histogram.Add(nominal_tty_AFII_histogram, -1)     
    zero_check(tty_rad_up_systematic_histogram)            
    syst_handler.add_uncertainty(name="var3c_Up_tty_nominal_Wty", hist=tty_rad_up_systematic_histogram)            
    tty_rad_dn_systematic_histogram = tty_rad_up_systematic_histogram.Clone()
    tty_rad_dn_systematic_histogram.Scale(-1.)
    zero_check(tty_rad_dn_systematic_histogram)            
    syst_handler.add_uncertainty(name="var3c_Down_tty_nominal_Wty", hist=tty_rad_dn_systematic_histogram) 
###################################################################
###############################################################
    ### muR_tty_nominal_Wty sys ###
    tty_muR_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_muR_Up_tty_nominal_Wty"+postfitstring).Clone(uh.id_generator())
    tty_muR_Up_histogram = format_histogram(hist=tty_muR_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    tty_muR_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(tty_muR_Up_histogram)            
    syst_handler.add_uncertainty(name="muR_Up_tty_nominal_Wty"+postfitstring, hist=tty_muR_Up_histogram)            

    tty_muR_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_muR_Dn_tty_nominal_Wty"+postfitstring).Clone(uh.id_generator())
    tty_muR_Dn_histogram = format_histogram(hist=tty_muR_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    tty_muR_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(tty_muR_Dn_histogram)            
    syst_handler.add_uncertainty(name="muR_Down_tty_nominal_Wty"+postfitstring, hist=tty_muR_Dn_histogram)      
###############################################################
###############################################################
    ### muF_tty_nominal_Wty sys ###
    tty_muF_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_muF_Up_tty_nominal_Wty"+postfitstring).Clone(uh.id_generator())
    tty_muF_Up_histogram = format_histogram(hist=tty_muF_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    tty_muF_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(tty_muF_Up_histogram)            
    syst_handler.add_uncertainty(name="muF_Up_tty_nominal_Wty"+postfitstring, hist=tty_muF_Up_histogram)            

    tty_muF_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_muF_Dn_tty_nominal_Wty"+postfitstring).Clone(uh.id_generator())
    tty_muF_Dn_histogram = format_histogram(hist=tty_muF_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    tty_muF_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(tty_muF_Dn_histogram)            
    syst_handler.add_uncertainty(name="muF_Down_tty_nominal_Wty"+postfitstring, hist=tty_muF_Dn_histogram)      
###############################################################
###############################################################
    ### PDF_tty_nominal_Wty sys ###
    tty_pdf_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_nominal_Wty").Clone(uh.id_generator())
    tty_pdf_Up_histogram.Add(ttyPDF_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_PDF_tty_nominal_Wty_stdDev").Clone(uh.id_generator()))
    tty_pdf_Up_histogram = format_histogram(hist=tty_pdf_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    tty_pdf_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(tty_pdf_Up_histogram)            
    syst_handler.add_uncertainty(name="PDF_Up_tty_nominal_Wty", hist=tty_pdf_Up_histogram)           
    tty_pdf_Dn_histogram = tty_pdf_Up_histogram.Clone()
    tty_pdf_Dn_histogram.Scale(-1.)
    zero_check(tty_pdf_Dn_histogram)
    syst_handler.add_uncertainty(name="PDF_Down_tty_nominal_Wty", hist=tty_pdf_Dn_histogram)
 
###############################################################
    ### nominal_tty_muR_Wty sys ###
    Wty_muR_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_muR_Up_Wty"+postfitstring).Clone(uh.id_generator())
    Wty_muR_Up_histogram = format_histogram(hist=Wty_muR_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Wty_muR_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Wty_muR_Up_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_muR_Up_Wty"+postfitstring, hist=Wty_muR_Up_histogram)            

    Wty_muR_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_muR_Dn_Wty"+postfitstring).Clone(uh.id_generator())
    Wty_muR_Dn_histogram = format_histogram(hist=Wty_muR_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Wty_muR_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(Wty_muR_Dn_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_muR_Down_Wty"+postfitstring, hist=Wty_muR_Dn_histogram)      

    ### nominal_tty_muF_Wty sys ###
    Wty_muF_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_muF_Up_Wty"+postfitstring).Clone(uh.id_generator())
    Wty_muF_Up_histogram = format_histogram(hist=Wty_muF_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Wty_muF_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Wty_muF_Up_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_muF_Up_Wty"+postfitstring, hist=Wty_muF_Up_histogram)            

    Wty_muF_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_muF_Dn_Wty"+postfitstring).Clone(uh.id_generator())
    Wty_muF_Dn_histogram = format_histogram(hist=Wty_muF_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Wty_muF_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(Wty_muF_Dn_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_muF_Down_Wty"+postfitstring, hist=Wty_muF_Dn_histogram)      

    ### nominal_tty_Herwig7_Wty sys ###
    Wty_PS_model_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_Herwig7_Wty"+postfitstring).Clone(uh.id_generator())
    Wty_PS_model_Up_histogram = format_histogram(hist=Wty_PS_model_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Wty_PS_model_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Wty_PS_model_Up_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_Herwig7_Up_Wty"+postfitstring, hist=Wty_PS_model_Up_histogram)             
    Wty_PS_model_Dn_histogram = Wty_PS_model_Up_histogram.Clone()
    Wty_PS_model_Dn_histogram.Scale(-1.)
    zero_check(Wty_PS_model_Dn_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_Herwig7_Down_Wty"+postfitstring, hist=Wty_PS_model_Dn_histogram)      

    ### nominal_tty_xsec_unc_Wty sys ###
    Wty_xsec_unc_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_nominal_tty_xsec_unc_Up_Wty"+postfitstring).Clone(uh.id_generator())
    Wty_xsec_unc_Up_histogram = format_histogram(hist=Wty_xsec_unc_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Wty_xsec_unc_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Wty_xsec_unc_Up_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_xsec_unc_Up_Wty"+postfitstring, hist=Wty_xsec_unc_Up_histogram)            
    Wty_xsec_unc_Dn_histogram = Wty_xsec_unc_Up_histogram.Clone()
    Wty_xsec_unc_Dn_histogram.Scale(-1.)
    zero_check(Wty_xsec_unc_Dn_histogram)            
    syst_handler.add_uncertainty(name="nominal_tty_xsec_unc_Down_Wty"+postfitstring, hist=Wty_xsec_unc_Dn_histogram)      

    ### ttbar_muR_shape sys ###
    ttbar_muR_shape_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_muR_shape_Shape_Up"+postfitstring).Clone(uh.id_generator())
    ttbar_muR_shape_Up_histogram = format_histogram(hist=ttbar_muR_shape_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_muR_shape_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_muR_shape_Up_histogram)            
    syst_handler.add_uncertainty(name="ttbar_muR_shape_Shape_Up"+postfitstring, hist=ttbar_muR_shape_Up_histogram)            

    ttbar_muR_shape_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_muR_shape_Shape_Down"+postfitstring).Clone(uh.id_generator())
    ttbar_muR_shape_Dn_histogram = format_histogram(hist=ttbar_muR_shape_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_muR_shape_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_muR_shape_Dn_histogram)            
    syst_handler.add_uncertainty(name="ttbar_muR_shape_Shape_Down"+postfitstring, hist=ttbar_muR_shape_Dn_histogram)      

    ### ttbar_muF_shape sys ###
    ttbar_muF_shape_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_muF_shape_Shape_Up"+postfitstring).Clone(uh.id_generator())
    ttbar_muF_shape_Up_histogram = format_histogram(hist=ttbar_muF_shape_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_muF_shape_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_muF_shape_Up_histogram)            
    syst_handler.add_uncertainty(name="ttbar_muF_shape_Shape_Up"+postfitstring, hist=ttbar_muF_shape_Up_histogram)            

    ttbar_muF_shape_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_muF_shape_Shape_Down"+postfitstring).Clone(uh.id_generator())
    ttbar_muF_shape_Dn_histogram = format_histogram(hist=ttbar_muF_shape_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_muF_shape_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_muF_shape_Dn_histogram)            
    syst_handler.add_uncertainty(name="ttbar_muF_shape_Shape_Down"+postfitstring, hist=ttbar_muF_shape_Dn_histogram)      

    ### ttbar_var3c_shape sys ###
    ttbar_var3c_shape_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_var3c_shape_Shape_Up"+postfitstring).Clone(uh.id_generator())
    ttbar_var3c_shape_Up_histogram = format_histogram(hist=ttbar_var3c_shape_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_var3c_shape_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_var3c_shape_Up_histogram)            
    syst_handler.add_uncertainty(name="ttbar_var3c_shape_Shape_Up"+postfitstring, hist=ttbar_var3c_shape_Up_histogram)            

    ttbar_var3c_shape_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_var3c_shape_Shape_Down"+postfitstring).Clone(uh.id_generator())
    ttbar_var3c_shape_Dn_histogram = format_histogram(hist=ttbar_var3c_shape_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_var3c_shape_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_var3c_shape_Dn_histogram)            
    syst_handler.add_uncertainty(name="ttbar_var3c_shape_Shape_Down"+postfitstring, hist=ttbar_var3c_shape_Dn_histogram)      

    ### ttbar_hdamp_shape sys ###
    ttbar_hdamp_shape_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_hdamp_shape_Shape_Up"+postfitstring).Clone(uh.id_generator())
    ttbar_hdamp_shape_Up_histogram = format_histogram(hist=ttbar_hdamp_shape_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_hdamp_shape_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_hdamp_shape_Up_histogram)            
    syst_handler.add_uncertainty(name="ttbar_hdamp_shape_Shape_Up"+postfitstring, hist=ttbar_hdamp_shape_Up_histogram)            

    ttbar_hdamp_shape_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_hdamp_shape_Shape_Down"+postfitstring).Clone(uh.id_generator())
    ttbar_hdamp_shape_Dn_histogram = format_histogram(hist=ttbar_hdamp_shape_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_hdamp_shape_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_hdamp_shape_Dn_histogram)            
    syst_handler.add_uncertainty(name="ttbar_hdamp_shape_Shape_Down"+postfitstring, hist=ttbar_hdamp_shape_Dn_histogram)      

    ### ttbar_PS_model_shape sys ###
    ttbar_PS_model_shape_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_PS_model_shape_Shape_Up"+postfitstring).Clone(uh.id_generator())
    ttbar_PS_model_shape_Up_histogram = format_histogram(hist=ttbar_PS_model_shape_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_PS_model_shape_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_PS_model_shape_Up_histogram)            
    syst_handler.add_uncertainty(name="ttbar_PS_model_shape_Shape_Up"+postfitstring, hist=ttbar_PS_model_shape_Up_histogram)            

    ttbar_PS_model_shape_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_ttbar_PS_model_shape_Shape_Down"+postfitstring).Clone(uh.id_generator())
    ttbar_PS_model_shape_Dn_histogram = format_histogram(hist=ttbar_PS_model_shape_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    ttbar_PS_model_shape_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(ttbar_PS_model_shape_Dn_histogram)            
    syst_handler.add_uncertainty(name="ttbar_PS_model_shape_Shape_Down"+postfitstring, hist=ttbar_PS_model_shape_Dn_histogram)      

    ### Hfakes norm sys ###
    Hfakes_norm_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Hfakes_norm_Up"+postfitstring).Clone(uh.id_generator())
    Hfakes_norm_Up_histogram = format_histogram(hist=Hfakes_norm_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Hfakes_norm_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Hfakes_norm_Up_histogram)            
    syst_handler.add_uncertainty(name="Hfakes_norm_Up"+postfitstring, hist=Hfakes_norm_Up_histogram)            

    Hfakes_norm_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Hfakes_norm_Down"+postfitstring).Clone(uh.id_generator())
    Hfakes_norm_Dn_histogram = format_histogram(hist=Hfakes_norm_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Hfakes_norm_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(Hfakes_norm_Dn_histogram)            
    syst_handler.add_uncertainty(name="Hfakes_norm_Down"+postfitstring, hist=Hfakes_norm_Dn_histogram)      


    ### Efakes norm sys ###
    Efakes_norm_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Efakes_norm_Up"+postfitstring).Clone(uh.id_generator())
    Efakes_norm_Up_histogram = format_histogram(hist=Efakes_norm_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Efakes_norm_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Efakes_norm_Up_histogram)            
    syst_handler.add_uncertainty(name="Efakes_norm_Up"+postfitstring, hist=Efakes_norm_Up_histogram)            

    Efakes_norm_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Efakes_norm_Down"+postfitstring).Clone(uh.id_generator())
    Efakes_norm_Dn_histogram = format_histogram(hist=Efakes_norm_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Efakes_norm_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(Efakes_norm_Dn_histogram)            
    syst_handler.add_uncertainty(name="Efakes_norm_Down"+postfitstring, hist=Efakes_norm_Dn_histogram)      


    ### Prompt_y norm sys ###
    Prompt_y_norm_Up_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Prompt_y_norm_Up"+postfitstring).Clone(uh.id_generator())
    Prompt_y_norm_Up_histogram = format_histogram(hist=Prompt_y_norm_Up_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Prompt_y_norm_Up_histogram.Add(nominal_histogram, -1)     
    zero_check(Prompt_y_norm_Up_histogram)            
    syst_handler.add_uncertainty(name="Prompt_y_norm_Up"+postfitstring, hist=Prompt_y_norm_Up_histogram)            

    Prompt_y_norm_Dn_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_Prompt_y_norm_Down"+postfitstring).Clone(uh.id_generator())
    Prompt_y_norm_Dn_histogram = format_histogram(hist=Prompt_y_norm_Dn_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Prompt_y_norm_Dn_histogram.Add(nominal_histogram, -1)     
    zero_check(Prompt_y_norm_Dn_histogram)            
    syst_handler.add_uncertainty(name="Prompt_y_norm_Down"+postfitstring, hist=Prompt_y_norm_Dn_histogram)      

    ### Other systematics ###
    for systematic in systematics:
        if not do_systematics:
            continue

	if not QUIET:
	    print "Unfold Results: Running systematic:",systematic

        if "_Up" in systematic or "_Down" in systematic:
            systematic_histogram = input_file.Get(obs.name + "_" + truth_level + "_bayes_asimov_" + systematic).Clone(uh.id_generator())
            systematic_histogram = format_histogram(hist=systematic_histogram, lumi=lumi, normalise=normalise, diff_index=diff_index)
            systematic_histogram.Add(nominal_histogram, -1)     
            zero_check(systematic_histogram)            
            syst_handler.add_uncertainty(name=systematic, hist=systematic_histogram)            

        elif systematic == "":
	    if not QUIET:
		print "do something"
            raw_input("WAIT")

    syst_handler.calculate_group_totals()

    for sys in syst_handler.uncertainties:
	if sys.name in syst_handler.added_sys:
	    if sys.name == "SIGNAL_PDF":
		continue;
	    matrix = sys.get_covariance_matrix()
	    uh.generate_json_covariance(obs.name, sys.name, data_histogram, matrix, file_path = "./Results_Step2/JSON/")

    ###-- Setup truth histograms, which you need for Chi2 and for plotting --###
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

    combine_tty_wty   = TFile("/afs/cern.ch/user/j/jmeshrek/public/forBinish/30_03_20_unfolding_inputs_rootfiles/combine_tty_wty.root", "READ")
    nominal_tty_nominal_Wty = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_nominal_tty_nominal_Wty")
    nominal_tty_nominal_Wty = format_histogram(hist=nominal_tty_nominal_Wty, lumi=lumi, normalise=normalise, diff_index=diff_index)
    nominal_tty_nominal_Wty.SetName("theory_nominal")
    syst_handler.add_prediction(nominal_tty_nominal_Wty.Clone(id_generator()), "theory_nominal")
    uh.generate_result_json(obs.name, "theory_nominal",     nominal_tty_nominal_Wty,         file_path = "./Results_Step2/JSON/")

    Herwig7_tty_Herwig7_Wty = combine_tty_wty.Get("h_"+new_hist_name+"_truth_combine_Herwig7_tty_Herwig7_Wty") 
    Herwig7_tty_Herwig7_Wty = format_histogram(hist=Herwig7_tty_Herwig7_Wty, lumi=lumi, normalise=normalise, diff_index=diff_index)
    Herwig7_tty_Herwig7_Wty.SetName("theory_PS")
    syst_handler.add_prediction(Herwig7_tty_Herwig7_Wty.Clone(id_generator()), "theory_PS")
    uh.generate_result_json(obs.name, "theory_PS",     Herwig7_tty_Herwig7_Wty,         file_path = "./Results_Step2/JSON/")
##################################################################
    ### Theory NLO ###
    #Just create covariances but do not add prediction to systematics
    theory_pred_file = TFile("/afs/cern.ch/user/j/jmeshrek/public/forBinish/30_03_20_unfolding_inputs_rootfiles/PL5_emu_mc16ade_ttgamma_nominal_emuonly.410389.root", "READ")
    if obs.name == "ph_pt":
            theory_xsec_nlo = theory_pred_file.Get("ph_pt_nlo_theory")
    elif obs.name == "ph_eta":
            theory_xsec_nlo = theory_pred_file.Get("ph_eta_nlo_theory")
    if obs.name == "dR_lep_ph":
            theory_xsec_nlo = theory_pred_file.Get("min_dRly_nlo_theory")
    if obs.name == "dPhi_lep":
            theory_xsec_nlo = theory_pred_file.Get("dPhill_nlo_theory")
    if obs.name == "dEta_lep":
            theory_xsec_nlo = theory_pred_file.Get("dEtall_nlo_theory")
    #Create Central-values histo and Set its BinContent from TGraphAsymmError
    hist_theory_xsec_nlo = nominal_tty_nominal_Wty.Clone()
    for i in range(hist_theory_xsec_nlo.GetNbinsX()+1):
            hist_theory_xsec_nlo.SetBinContent(i+1, theory_xsec_nlo.GetY()[i])
    if normalise:
            #Create Max.-values and Min.-values histos and Set their BinContent from TGraphAsymmError
            hist_theory_xsec_nlo_up = hist_theory_xsec_nlo.Clone()
            hist_theory_xsec_nlo_dn = hist_theory_xsec_nlo.Clone()
            for i in range(hist_theory_xsec_nlo.GetNbinsX()+1):
                hist_theory_xsec_nlo_up.SetBinContent(i+1, theory_xsec_nlo.GetEYhigh()[i])
                hist_theory_xsec_nlo_dn.SetBinContent(i+1, theory_xsec_nlo.GetEYlow()[i])
            #multiply (bin_content/bin_width) by bin_width
            for i in range(hist_theory_xsec_nlo.GetNbinsX()+1):
                hist_theory_xsec_nlo.SetBinContent(i, (hist_theory_xsec_nlo.GetBinContent(i) * hist_theory_xsec_nlo.GetBinWidth(i)) )
                hist_theory_xsec_nlo_up.SetBinContent(i, (hist_theory_xsec_nlo.GetBinContent(i) +  (hist_theory_xsec_nlo_up.GetBinContent(i) * hist_theory_xsec_nlo_up.GetBinWidth(i)) ) )
                hist_theory_xsec_nlo_dn.SetBinContent(i, (hist_theory_xsec_nlo.GetBinContent(i) -  (hist_theory_xsec_nlo_dn.GetBinContent(i) * hist_theory_xsec_nlo_dn.GetBinWidth(i)) ) )
            #Normalize histos to Integral
            hist_theory_xsec_nlo.Scale(1/hist_theory_xsec_nlo.Integral())
            hist_theory_xsec_nlo_up.Scale(1/hist_theory_xsec_nlo_up.Integral())
            hist_theory_xsec_nlo_dn.Scale(1/hist_theory_xsec_nlo_dn.Integral())
            #Divide (normalized_bin_content_to_integral) by bin_width
            for i in range(hist_theory_xsec_nlo.GetNbinsX()+1):
                hist_theory_xsec_nlo.SetBinContent(i, (hist_theory_xsec_nlo.GetBinContent(i) / hist_theory_xsec_nlo.GetBinWidth(i)) )
                hist_theory_xsec_nlo_up.SetBinContent(i, (hist_theory_xsec_nlo_up.GetBinContent(i) / hist_theory_xsec_nlo_up.GetBinWidth(i)) )
                hist_theory_xsec_nlo_dn.SetBinContent(i, (hist_theory_xsec_nlo_dn.GetBinContent(i) / hist_theory_xsec_nlo_dn.GetBinWidth(i)) )
            #Put back values from histo into TGraphAsymmError
            for i in range(hist_theory_xsec_nlo.GetNbinsX()+1):
                theory_xsec_nlo.SetPoint(i,hist_theory_xsec_nlo.GetBinCenter(i+1) , hist_theory_xsec_nlo.GetBinContent(i+1))
                theory_xsec_nlo.SetPointError(i, 0, 0, ( hist_theory_xsec_nlo.GetBinContent(i+1)    - hist_theory_xsec_nlo_dn.GetBinContent(i+1) ),
                 ( hist_theory_xsec_nlo_up.GetBinContent(i+1) - hist_theory_xsec_nlo.GetBinContent(i+1)  ))

    hist_theory_xsec_nlo.SetName("theory_prediction_nlo")
    uh.generate_result_json(obs.name, "theory_prediction_nlo",     hist_theory_xsec_nlo,         file_path = "./Results_Step2/JSON/")
##################################################################
    syst_handler.draw_summary_table(decimal_places=2, path="./Results_Step2/")
    syst_handler.draw_summary_plot(path="./Results_Step2/")
    syst_handler.draw_full_table(   decimal_places=4, path="./Results_Step2/")
  
    l_unfolded_stat_rel      = copy(syst_handler.get_stat_rel())
    l_unfolded_syst_up_rel   = copy(syst_handler.get_syst_up_rel())
    l_unfolded_syst_down_rel = copy(syst_handler.get_syst_down_rel())
    l_unfolded_tot_up_rel   = copy(syst_handler.get_tot_up_rel())
    l_unfolded_tot_down_rel = copy(syst_handler.get_tot_down_rel())

    tNbins = obs.nbins
    h_stat_rel = nominal_tty_nominal_Wty.Clone()
    h_syst_up_rel = nominal_tty_nominal_Wty.Clone()
    h_syst_down_rel = nominal_tty_nominal_Wty.Clone()
    h_tot_up_rel = nominal_tty_nominal_Wty.Clone()
    h_tot_down_rel = nominal_tty_nominal_Wty.Clone()
	
    for  i in xrange(0,tNbins):
        h_stat_rel.SetBinContent(i+1,  l_unfolded_stat_rel[i])
        h_syst_up_rel.SetBinContent(i+1,  l_unfolded_syst_up_rel[i])
        h_syst_down_rel.SetBinContent(i+1,  l_unfolded_syst_down_rel[i])
        h_tot_up_rel.SetBinContent(i+1,  l_unfolded_tot_up_rel[i])
        h_tot_down_rel.SetBinContent(i+1,  l_unfolded_tot_down_rel[i])

    isnormed = ""
    if normalised:
	 isnormed = "normalised_" 
    out = TFile("./Results_Step2/" + obs.name + "_" + isnormed + "uncertainties_" + channel + "_"+str(n_iter)+"itr"+".root", "RECREATE")
    print "Results saved to"
    print out
    data_histogram.SetName("data_unfolded") 
    nominal_histogram.SetName("nominal_asimov") # unfolded nominal_asimov
#    h_stat_rel.SetName("stat_rel")
#    h_syst_up_rel.SetName("syst_up_rel")
#    h_syst_down_rel.SetName("syst_down_rel")
#    h_tot_up_rel.SetName("tot_up_rel")
#    h_tot_down_rel.SetName("tot_down_rel")
    data_histogram.Write()
    nominal_histogram.Write()
    nominal_tty_nominal_Wty.Write()            # truth-level nominal_tty_nominal_Wty
    Herwig7_tty_Herwig7_Wty.Write()            # truth-level Herwig7_tty_Herwig7_Wty
#    h_stat_rel.Write()
#    h_syst_up_rel.Write()
#    h_syst_down_rel.Write()
#    h_tot_up_rel.Write()
#    h_tot_down_rel.Write()
'''
#############################################
###               MAIN LOOP               ###
#############################################
for obs in observables:

    if debug:
        print "Running on Variable :",obs.name
    input_file = TFile("./Results_Step1/"+obs.name + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
##    ttyPDF_file = TFile("./Results_Step1/"+obs.name + "_ttyPDF_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
    gROOT.cd()

    if do_particle:
            GetResults(obs=obs, input_file=input_file, truth_level="particle", normalise=normalised, diff_index=-1)
    if do_parton:
            GetResults(obs=obs, input_file=input_file, truth_level="parton", normalise=normalised, diff_index=-1)
    input_file.Close()
