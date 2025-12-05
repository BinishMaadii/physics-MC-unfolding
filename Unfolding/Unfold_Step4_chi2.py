#!/usr/bin/env python

""" calculate_chi2_values.py: Script to calculate chi2 and p-values given JSON input """

"""
usage: python do_reco_plots <do_systematics> <obs: ph_pt top_y ttbar_pt>
"""

import sys
import json
import pickle
import numpy as np
import atlas_labels_13 as al
import unfold_config as config
from unfold_config import *
from scipy.stats      import chisqprob

from copy   import copy
from ROOT import gRandom, gSystem, TH1, TH1D, TH1F, TH2D,  TLegend, TFile, TCanvas, TRandom3, SetOwnership, gROOT
from os     import listdir
from pprint import pprint
from math   import floor,log10
from math import *
import math
from decimal import *

TH1.SetDefaultSumw2()
AtlasStyle = al.atlasStyle()
AtlasStyle.SetErrorX(0.5)
AtlasStyle.SetPaintTextFormat("4.2f");
AtlasStyle.SetPalette(1)
AtlasStyle.SetPadTopMargin(    0.05)
AtlasStyle.SetPadRightMargin(  0.15)
AtlasStyle.SetPadBottomMargin( 0.20)
AtlasStyle.SetPadLeftMargin(   0.15)
gROOT.SetStyle("ATLAS")
gROOT.ForceStyle()
gROOT.SetBatch(True)
al.set_palette("green2",99)

###-- Config options (can be overwritten by args) --###
observables     = config.OBSERVABLES
channel         = CHANNELS
do_parton       = False
do_particle     = False
n_iter = config.NUMBER_OF_ITERATIONS

arguments = sys.argv
debug = False
###-- Flags for program behaviour --###

if "do_parton" in str(arguments):
    do_parton = True

if "do_particle" in str(arguments):
    do_particle = True

if not (do_parton or do_particle):
    print "ERROR: You must specify at least one truth level to make migration matrices!"
    print "       An format should be:"
    print "       > python do_migration_matrices do_parton do_particle obs: ph_pt"

###-- Override default observables --###
if "obs:" in str(arguments):
    observables = []
    use_string = False
    for i in arguments:
        if use_string:
            observables.append(config.get_observable(i))
            print "do_reco_plots: Adding observable ",str(i)                
        if i == "obs:":
            use_string = True ###-- Everything after this point is an observable to unclude --###

def get_latex_name(name):

    """ Returns the latex string for a variable """

    if name == "ph_pt":
        return "p_{T}(#gamma) [GeV]"
    if name == "ph_eta":
        return "|#eta(#gamma)|"
    if name == "dR_lep_ph":  
        return "|#Delta R(lep, #gamma)|" 
    if name == "dEta_lep":  
        return "|#Delta#eta(lep)|" 
    if name == "dPhi_lep":  
        return "|#Delta#phi(lep)|" 




    return "no string"
    
def print_summary_table(chi2_values, output_file_path):

    ###-- Work out variable name --###

    is_normalised = False
    norm_string = ""
    if config.normalise:
        is_normalised = True
        norm_string = "_normalised"

    names = []
    for i in range(0, len(chi2_values)):

        if "ph_pt" in chi2_values[i][0]:
            names.append("$p_{T}(\gamma)$")
        if "ph_eta" in chi2_values[i][0]:
            names.append("$|\eta(\gamma)|$")
        if "dR_lep_ph" in chi2_values[i][0]:  
	    names.append("$\Delta R(\\text{lepton},\gamma)$") 
        if "dEta_lep" in chi2_values[i][0]:  
	    names.append("$\Delta\eta(\\text{lepton},\\text{lepton})$") 
        if "dPhi_lep" in chi2_values[i][0]:  
	    names.append("$\Delta\phi(\\test{lepton},\\text{lepton})$") 

    output_tex_file_name = output_file_path + "chi2_values_" + str(chi2_values[i][0]) + norm_string + ".tex" 
    output_file = open(output_tex_file_name, 'w')

    column_numbers = "l"
    title_names  = "  "
    title_names2 = "Predictions "
    for i in range(0, len(chi2_values)):
        column_numbers = column_numbers + " | c c "
        title_names  = title_names  + "& \\multicolumn{2}{c}{" + names[i] + "}"
        title_names2 = title_names2 + "& $\chi^2$/NDF & $p$-value "
    title_names  = title_names  + "\\\\\n"
    title_names2 = title_names2 + "\\\\\n"
    
    
    output_file.write("\\begin{table}\n")
    output_file.write("\\centering\n")
    output_file.write("\\begin{tabular}{" + column_numbers + "}\n")
    output_file.write("\\toprule\n")
    output_file.write(title_names)
    output_file.write(title_names2)
    output_file.write("\\midrule\n")

    ###-- Work out how many lines we need i.e. how many MC samples we have --###
    lines = []
    chi2_key  = 0
    ndf_key   = 1
    pval_key  = 2
    latex_key = 3

    for mc_sample in range(1, len(chi2_values[0])):
        line = str(chi2_values[0][mc_sample][latex_key]) 

        for variable in range(0, len(chi2_values)):
            line = line + " & " + str(chi2_values[variable][mc_sample][chi2_key]) + "/" +  str(chi2_values[variable][mc_sample][ndf_key]) + " & "
            if chi2_values[variable][mc_sample][pval_key] == 0.0:
               line = line + "<0.01"
            else: 
                line = line + str(chi2_values[variable][mc_sample][pval_key] )

        line = line + "\\\\\n"
        output_file.write(line)

    output_file.write("\\bottomrule\n")
    output_file.write("\\end{tabular}\n")

    ###-- Captions and labels --###
    if not is_normalised:
      if channel == "sinlepton":
         output_file.write("\\caption{$\chi^2$ values between the absolute unfolded cross-section and various predictions from the MC simulation in the single lepton channel. The number of degrees of freedom (NDF) is equal to the number of bins in the distribution.}\n")
      else:
         output_file.write("\\caption{$\chi^2$ values between the absolute unfolded cross-section and various predictions from the MC simulation in the dilepton channel. The number of degrees of freedom (NDF) is equal to the number of bins in the distribution.}\n") 
      output_file.write("\\label{tab:chi2_" + str(chi2_values[i][0]) + norm_string +"}\n")
    else:
      if channel == "sinlepton":
         output_file.write("\\caption{$\chi^2$ values between the normalised unfolded cross-section and various predictions from the MC simulation in the single lepton channel. The number of degrees of freedom (NDF) is equal to one less than the number of bins in the distribution.}\n")
      else:
         output_file.write("\\caption{$\chi^2$ values between the normalised unfolded cross-section and various predictions from the MC simulation in the dilepton channel. The number of degrees of freedom (NDF) is equal to the number of bins in the distribution.}\n")  
      output_file.write("\\label{tab:chi2_normalised_" + str(chi2_values[i][0]) + norm_string +"}\n")

    output_file.write("\\end{table}\n")
    output_file.close()
    print "chi2 wrote to"
    print output_file
    
def get_result_vector(input_file_name):

    """ Function to return the matrix of results in column form """

    with open(input_file_name) as data_file: 
        data = json.load(data_file)

        ###-- Work out dimensions of the matrix from number of bins --###
        nbins   = data["NBINS"]
        entries = [] 
        row     = []

        stopping_point = nbins
        if config.normalise:
            stopping_point = nbins-1  ### use 1 less bin for normalised distributions
            
        for i in range(0, stopping_point): ###-- 0 bin is underflow, we don't care about all those 0s --###
            bin_key = "BIN_" + str(i) 
            row.append(data[bin_key])
        entries.append(row)

        ###-- Return a numpy matrix --###
        results_matrix = np.matrix(entries)

        return results_matrix

def get_covariance_matrix(input_file_name, variable, full = False):

    """ Function to return a covariance matrix from a given file """

    with open(input_file_name) as data_file: 
        data = json.load(data_file)

        ###-- Work out dimensions of the matrix from number of bins --###
        nbins   = data["NBINS"]
        if debug:
            print "Number of bins = ",nbins
        entries = []

	histpre = ""
    	if config.normalise:
    	        histpre = "normalised_"
	data_nominal = open("./Results_Step2/JSON/"+histpre+variable+"_nominal_"+"prefit_"+channel+".json","r")
	mc_nominal = open("./Results_Step2/JSON/"+histpre+variable+"_nominal_tty_nominal_Wty_"+"prefit_"+channel+".json","r")
        data_nominal_js = json.load(data_nominal)
        mc_nominal_js = json.load(mc_nominal)

        stopping_point = nbins
        if config.normalise and not full:
            stopping_point = nbins-1  ### use 1 less bin for normalised distributions

        ###-- Constuct a list of the entries --###
        for i in range(0, stopping_point): ###-- 0 bin is underflow, we don't care about all those 0s --###
            row     = []            
            for j in range(0, stopping_point):
                binkey = "BIN_" + str(i) + "_" + str(j) + "_COVA" 
		mccov = data[binkey]

		binkey_i    = "BIN_" + str(i) + "_SYMM"
		binkey_j    = "BIN_" + str(j) + "_SYMM"
		weight_data = data_nominal_js[binkey_i]*data_nominal_js[binkey_j]
		weight_mc = mc_nominal_js[binkey_i]*mc_nominal_js[binkey_j]

		newmccov = mccov * weight_data / weight_mc
	
                row.append(newmccov)
            entries.append(row)

        ###-- Return a numpy matrix --###
        covariance_matrix = np.matrix(entries)

        return covariance_matrix

def get_stat_covariance_matrix(variable, full = False):

    """ Function to return a covariance matrix from a given file """
    histpre = ""
    if config.normalise:
            histpre = "normalised_"
    with open("./Results_Step1/JSON/"+histpre+variable+"_data_"+"prefit_"+channel+"_correlation.json") as data_file:
        data = json.load(data_file)
	histpre = ""
	if config.normalise:
	    histpre = "normalised_"
        data_file_2 = open("./Results_Step2/JSON/"+histpre+variable+"_nominal_"+"prefit_"+channel+".json","r")
        data2 = json.load(data_file_2)

        ###-- Work out dimensions of the matrix from number of bins --###
        nbins   = data["NBINS"]
        entries = [] 

        stopping_point = nbins
        if config.normalise and not full:
            stopping_point = nbins-1  ### use 1 less bin for normalised distributions
            
        ###-- Constuct a list of the entries --###
        for i in range(0, stopping_point): ###-- 0 bin is underflow, we don't care about all those 0s --###
            row     = []            
            for j in range(0, stopping_point):
                
                bin1_key    = "BIN_" + str(i) + "_SYMM" 
                bin2_key    = "BIN_" + str(j) + "_SYMM"
                bincorr_key = "BIN_" + str(i) + "_" + str(j) + "_CORR"

                row.append(data2[bin1_key] * data2[bin2_key] * data[bincorr_key])
	    entries.append(row)

        ###-- Return a numpy matrix --###
        covariance_matrix = np.matrix(entries)

        return covariance_matrix

def get_list_of_systematics(variable, path_to_files = "./JSON/"):

    """ Search a directory for all JSON files associated with a variable """
    
    files = listdir(path_to_files)
    selected_systematics = []
    
    for i in files:
        if "nominal" in i:
	    continue
        if "PPT_" in i:
	    continue
        if config.normalise:
	    if "normalised" in i and variable in i and "covariance.json" in i and channel in i:
                selected_systematics.append(path_to_files + i)
        else:
            if variable in i and not "normalised" in i and "covariance.json" in i and channel in i:
                selected_systematics.append(path_to_files + i)

    return selected_systematics

def print_covariance_matrix(matrix, variable, path_to_write):

    """ Function to make a .tex file containing a table of a covaraince matrix """

    if not QUIET:
	print "Print covariance table "
    if debug:
        "Print covariance matrix:",matrix
    
    name = "not found"
    if "ph_pt" in variable:
        name = "absolute $p_{T}(\gamma)$"
    if "ph_eta" in variable:
        name = "absolute $|\eta(\gamma)|$"
    if "dR_lep_ph" in variable: 
        name = "absolute $|\Delta R(lep,\gamma)|$" 
    if "dEta_lep" in variable: 
        name = "absolute $|\Delta\eta(lep)|$" 
    if "dPhi_lep" in variable: 
        name = "absolute $|\Delta\phi(lep)|$" 

    if config.normalise:
        name = name.replace("absolute","normalised")
    output_tex_file_name = path_to_write + str(variable) +"_" + channel + "_covariance.tex"
    output_file = open(output_tex_file_name, 'w')

    nbins = matrix.shape[0] ###-- Assume sqaure matrix --###
    columns = ""
    for i in range(0,nbins):
        columns = columns + " c"
    output_file.write("\\begin{table}\n")
    output_file.write("\\centering\n")

    if channel == "sinlepton":    
     output_file.write("\\caption{Full covariance matrix for the " + name + " observable in the single lepton channel.}\n")
    else:
     output_file.write("\\caption{Full covariance matrix for the " + name + " observable in the dilepton channel.}\n")
    output_file.write("\\scalebox{0.8}{\n")
    output_file.write("\\begin{tabular}{" + columns + "}\n")
    output_file.write("\\toprule\n")
    for i in range(0, nbins):
        row = ""
        for j in range(0, nbins):
            entry = matrix[i,j]*(10**7)
            entry = round(entry, 3)
            entry = entry/(10**7)
            #row = row + str( matrix[i,j] )
            row = row + str( entry )            
            if not j == nbins-1:
                row = row + " & "
        row = row + "\\\\\n"
        output_file.write(row)
    output_file.write("\\bottomrule\n")
    output_file.write("\\end{tabular}\n")
    output_file.write("\\label{tab:covariance_" + variable + "_" + channel + "}\n")
    output_file.write("}\n")

    output_file.write("\\end{table}\n")
    output_file.close()
    print "Covariance table printed to"
    print output_file

    return

def print_correlation_matrix(matrix, variable, nominal, path_to_write, stat=False):

    """ Function to make a .tex file containing a table of a covaraince matrix """

    if not QUIET:
	print "Print correlation table "
    if debug:
        "Print correlation matrix:",matrix
    
    name = "not found"
    if "ph_pt" in variable:
        name = "absolute $p_{T}(\gamma)$"
    if "ph_eta" in variable:
        name = "absolute $\eta(\gamma)$"
    if "dR_lep_ph" in variable: 
        name = "absolute $\Delta R(\\text{lepton},\gamma)$" 
    if "dEta_lep" in variable: 
        name = "absolute $\Delta\eta(\\text{lepton},\\text{lepton})$" 
    if "dPhi_lep" in variable: 
        name = "absolute $\Delta\phi(\\text{lepton},\\text{lepton})$" 

    output_tex_file_name = path_to_write + str(variable) +"_" + channel + "_correlation"
    if config.normalise:
            output_tex_file_name += "_normalised"
            name = name.replace("absolute","normalised")
    if stat:
	    output_tex_file_name += "_stat"
    output_tex_file_name += ".tex"
    output_file = open(output_tex_file_name, 'w')

    nbins = matrix.shape[0] ###-- Assume sqaure matrix --###
    columns = ""
    for i in range(0,nbins+1):
        columns = columns + " c"
	if i == 0:
	    columns = columns + "|"
    output_file.write("\\begin{table}\n")
    output_file.write("\\centering\n")

    if channel == "sinlepton":    
     output_file.write("\\caption{Full correlation matrix for the " + name + " observable in the single lepton channel.}\n")
    else:
     output_file.write("\\caption{Full correlation matrix for the " + name + " observable in the e$\mu$ channel, accounting for the statistical and systematic uncertainties.}\n")
    if obs.name == "ph_pt":
        output_file.write("\\scalebox{0.48}{\n")
    else:
        output_file.write("\\scalebox{0.6}{\n")
    output_file.write("\\begin{tabular}{" + columns + "}\n")
    output_file.write("\\toprule\n")
    header_line = ""
    if obs.name == "ph_pt":
	header_line = "Bin GeV"
    else:
	header_line = "Bin"
    for i in range(0, nominal.GetNbinsX()):
	header_line = header_line  + " & " + str(round(nominal.GetXaxis().GetBinLowEdge(i+1),2)) + " - " + str(round(nominal.GetXaxis().GetBinUpEdge(i+1),2))
    header_line = header_line + "\\\\\n \\hline"
    output_file.write(header_line)
    totalcov = 0
    for i in range(0, nbins):
        row = str(round(nominal.GetXaxis().GetBinLowEdge(i+1), 2)) + " - " + str(round(nominal.GetXaxis().GetBinUpEdge(i+1), 2)) + " & "
        for j in range(0, nbins):
	    sig_i = math.sqrt(matrix[i,i])
	    sig_j = math.sqrt(matrix[j,j])
	    binw_i = nominal.GetXaxis().GetBinWidth(i+1)
	    binw_j = nominal.GetXaxis().GetBinWidth(j+1)
	    totalcov += binw_i*binw_j*matrix[i,j]
	    entry = matrix[i,j]
	    entry = entry/(sig_i*sig_j)
	    entry = "%.2f"%(round(entry,2))
            #row = row + str( matrix[i,j] )
	    entry_str = str(entry)
	    if i == j:
		entry = "\\textbf{" + entry +"}"
            row = row + str( entry )            
            if not j == nbins-1:
                row = row + " & "
        row = row + "\\\\\n"
        output_file.write(row)
    output_file.write("\\bottomrule\n")
    output_file.write("\\end{tabular}\n")
    if normalise:
        output_file.write("\\label{tab:correlation_" + variable + "_normalised" + "_" + channel + "}\n")
    else:
        output_file.write("\\label{tab:correlation_" + variable + "_" + channel + "}\n")
    output_file.write("}\n")

    if config.normalise:
        name = name.replace("absolute","normalised")
    output_file.write("\\end{table}\n")
    output_file.write("total cov")
    output_file.write(str(math.sqrt(totalcov)))
    output_file.close()
    print "Correlation table printed to"
    print output_file

    return

chi2_values      = [] ###-- This is so we can make a table later with multiple vairables --###
chi2_values_norm = [] ###-- Probably want to keep the absolute and normalised seperate --###

for obs in observables:
    variable = obs.name

    input_file = TFile("./Results_Step1/"+obs.name + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
    nominal_histogram = input_file.Get(obs.name + "_parton_bayes_asimov_nominal_tty_nominal_Wty").Clone()

    matrix = get_stat_covariance_matrix(variable)
    matrix_full = get_stat_covariance_matrix(variable, True)
    print_correlation_matrix(matrix_full, variable, nominal_histogram, "./Results_Step4/", True)

    print "obsname", obs.name

    if not QUIET:
	print "stat covariance"
	print matrix
    
    systematics = get_list_of_systematics(variable, "./Results_Step2/JSON/")
    if not QUIET:
	print "Found the following systematics:"
    for syst in systematics:
	if not QUIET:
	    print "   ",syst
	sysmatrix = get_covariance_matrix(syst, variable)
	sysmatrix_full = get_covariance_matrix(syst, variable, True)
	if not QUIET:
	    print sysmatrix
	matrix = matrix + sysmatrix
	matrix_full = matrix_full + sysmatrix_full
    
    ###-- Print out the full covariance matrix --###
    print_covariance_matrix(matrix_full, variable, "./Results_Step4/")
    print_correlation_matrix(matrix_full, variable, nominal_histogram, "./Results_Step4/")
    
    ###-- loop through MC truth samples and calculate chi2 and p-value for each --###
    if not QUIET:
	print "Getting JSON files"
    
    histpre = ""
    if config.normalise:
	histpre = "normalised_"
    data = get_result_vector("./Results_Step2/JSON/"+ histpre + variable + "_result_" +"prefit_"+channel + ".json")
    theory_nominal     = get_result_vector("./Results_Step2/JSON/"+ histpre + variable + "_theory_nominal_" +"prefit_"+ channel + ".json")
    theory_diff_nominal     = (data - theory_nominal)
    theory_PS     = get_result_vector("./Results_Step2/JSON/"+ histpre + variable + "_theory_PS_" +"prefit_"+ channel + ".json")
    theory_diff_PS     = (data - theory_PS)
    theory_prediction_nlo     = get_result_vector("./Results_Step2/JSON/"+ histpre + variable + "_theory_prediction_nlo_" +"prefit_"+ channel + ".json")
    theory_diff_prediction_nlo     = (data - theory_prediction_nlo)
                
    if not QUIET:
	print "Covariance"
    	print matrix
    	print "Covariance inverted"
    	print matrix.I
    	print "Unfolded"
    	print np.transpose(data)
    	print np.transpose(theory_nominal)
    	print np.transpose(theory_PS)

    if not QUIET:
	print "Calculating Chi2"
    chi2_nominal     = round((theory_diff_nominal * (matrix.I * np.transpose(theory_diff_nominal))).item(0),1)
    chi2_PS     = round((theory_diff_PS * (matrix.I * np.transpose(theory_diff_PS))).item(0),1)
    chi2_prediction_nlo     = round((theory_diff_prediction_nlo * (matrix.I * np.transpose(theory_diff_prediction_nlo))).item(0),1)

    ndf = matrix.shape[0]
#    if config.normalise:
#	ndf = ndf - 1
    
    if not QUIET:
	print " "
    	print "Variable :",variable
    	print "NDF = ",ndf
    	print "CHI2 t$\bar{t}\gamma$ + Wt$\gamma$ (MadGraph5+Pythia8)", chi2_nominal, chisqprob(chi2_nominal,ndf)
    	print "CHI2 t$\bar{t}$\gamma$ + Wt$\gamma$ (MadGraph5+Pythia8)", chi2_PS, chisqprob(chi2_PS,ndf)
    	print "CHI2 Theory NLO", chi2_prediction_nlo, chisqprob(chi2_prediction_nlo,ndf)

    nominal_string            = "t$\bar{t}\gamma$ + Wt$\gamma$ (MadGraph5+\\textsc{Pythia}8)"
    PS_string                 = "t$\bar{t}\gamma$ + Wt$\gamma$ (MadGraph5+\\textsc{Herwig}7)"
    prediction_nlo_string     = "Theory NLO"
    
    chi2_values.append( [ variable,
                          [chi2_nominal, ndf, round(chisqprob(chi2_nominal, ndf),2), nominal_string],
                          [chi2_PS, ndf, round(chisqprob(chi2_PS, ndf),2), PS_string],
                          [chi2_prediction_nlo, ndf, round(chisqprob(chi2_prediction_nlo, ndf),2), prediction_nlo_string],
                        ] )

#    chi2_values.append( [ variable + "_" + channel,
#                           [chi2_nominal, ndf, round(chisqprob(chi2_nominal, ndf),2), nominal_string],
#                           [chi2_PS, ndf, round(chisqprob(chi2_PS, ndf),2), PS_string],
#                           [chi2_prediction_nlo, ndf, round(chisqprob(chi2_prediction_nlo, ndf),2), prediction_nlo_string],
#                        ] )

###-- Print out summary chi2 table --###
print_summary_table(chi2_values,      "./Results_Step4/") 

