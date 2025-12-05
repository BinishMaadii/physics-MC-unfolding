"""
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

TH1.SetDefaultSumw2(True)
prefit = PREFIT
lumi           = config.LUMINOSITY
channel        = CHANNELS
n_iter = config.NUMBER_OF_ITERATIONS
normalised = config.normalise
truth_level = "particle"

nbs = 1000
nvar = -1
save = True
debug = False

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

def print_covariance_matrix(matrix, histograms, path_to_write):

    """ Function to make a .tex file containing a table of a covaraince matrix """

    if not QUIET:
	print "Print covariance table "
    if debug:
        "Print covariance matrix:",matrix
    
    output_tex_file_name = path_to_write + "bootstrap_statcova_" + channel
    if config.normalise:
            output_tex_file_name += "_normalised"
    output_tex_file_name += ".tex"
    output_file = open(output_tex_file_name, 'w')

    nbins = dimension ###-- Assume sqaure matrix --###
    columns = ""
    for i in range(0,nbins):
        columns = columns + " c"
	if i == 0:
	    columns = columns + "|"
    output_file.write("\\begin{table}\n")
    output_file.write("\\centering\n")

    if channel == "sinlepton":    
     output_file.write("\\caption{Full bootstrap stat covariance matrix for the single lepton channel.}\n")
    else:
     output_file.write("\\caption{Full bootstrap stat covariance matrix for the dilepton channel.}\n")
    output_file.write("\\scalebox{0.5}{\n")
    output_file.write("\\begin{tabular}{" + columns + "}\n")
    output_file.write("\\toprule\n")
    header_line = "Bin"
    for hist in histograms:
	for i in range(0, hist.GetNbinsX()):
	    header_line = header_line  + " & " + str(hist.GetXaxis().GetBinLowEdge(i+1)) + " - " + str(hist.GetXaxis().GetBinUpEdge(i+1))

    header_line = header_line + "\\\\\n \\hline"
    output_file.write(header_line)
    obsindex = 0
    for i in range(0, nbins):
	bin_obs_x = 0
	if ((i+1 <= binnum_hi[obsindex]) and (i+1 >= binnum_lo[obsindex])):
	    bin_obs_x = i+1 - binnum_lo[obsindex] + 1
	else: 
	    obsindex += 1
	    bin_obs_x = i+1 - binnum_lo[obsindex] + 1

        row = str(histograms[obsindex].GetXaxis().GetBinLowEdge(bin_obs_x)) + " - " + str(histograms[obsindex].GetXaxis().GetBinUpEdge(bin_obs_x)) + " & "
        for j in range(0, nbins):
	    if debug:
		print "matrix",i,i
	    	print matrix[i][i]
	    	print "matrix",j,j
	    	print matrix[j][j]
	    entry = matrix[i][j]
	    #entry = "%.2f"%(round(entry,2))
            #row = row + str( matrix[i,j] )
	    entry_str = str(entry)
            row = row + str( entry )            
            if not j == nbins-1:
                row = row + " & "
	row = row + "\\\\\n"
        output_file.write(row)

    output_file.write("\\bottomrule\n")
    output_file.write("\\end{tabular}\n")
    output_file.write("\\label{tab:bootstrap_statcovariance_" + channel + "}\n")
    output_file.write("}\n")

    output_file.write("\\end{table}\n")
    output_file.close()
    print "bootstrap covariance table printed to"
    print output_file
    return

def print_correlation_matrix(matrix, histograms, path_to_write):

    """ Function to make a .tex file containing a table of a covaraince matrix """

    if not QUIET:
	print "Print correlation table "
    if debug:
        "Print correlation matrix:",matrix
    
    output_tex_file_name = path_to_write + "bootstrap_statcorr_" + channel
    if config.normalise:
            output_tex_file_name += "_normalised"
    output_tex_file_name += ".tex"
    output_file = open(output_tex_file_name, 'w')

    nbins = dimension ###-- Assume sqaure matrix --###
    columns = ""
    for i in range(0,nbins):
        columns = columns + " c"
	if i == 0:
	    columns = columns + "|"
    output_file.write("\\begin{table}\n")
    output_file.write("\\centering\n")

    if channel == "sinlepton":    
     output_file.write("\\caption{Full bootstrap stat correlation matrix for the single lepton channel.}\n")
    else:
     output_file.write("\\caption{Full bootstrap stat correlation matrix for the dilepton channel.}\n")
    output_file.write("\\scalebox{0.5}{\n")
    output_file.write("\\begin{tabular}{" + columns + "}\n")
    output_file.write("\\toprule\n")
    header_line = "Bin"
    for hist in histograms:
	for i in range(0, hist.GetNbinsX()):
	    header_line = header_line  + " & " + str(hist.GetXaxis().GetBinLowEdge(i+1)) + " - " + str(hist.GetXaxis().GetBinUpEdge(i+1))

    header_line = header_line + "\\\\\n \\hline"
    output_file.write(header_line)
    obsindex = 0
    for i in range(0, nbins):
	bin_obs_x = 0
	if ((i+1 <= binnum_hi[obsindex]) and (i+1 >= binnum_lo[obsindex])):
	    bin_obs_x = i+1 - binnum_lo[obsindex] + 1
	else: 
	    obsindex += 1
	    bin_obs_x = i+1 - binnum_lo[obsindex] + 1

        row = str(histograms[obsindex].GetXaxis().GetBinLowEdge(bin_obs_x)) + " - " + str(histograms[obsindex].GetXaxis().GetBinUpEdge(bin_obs_x)) + " & "
        for j in range(0, nbins):
	    if debug:
		print "matrix",i,i
	    	print matrix[i][i]
	    	print "matrix",j,j
	    	print matrix[j][j]
	    sig_i = math.sqrt(matrix[i][i])
	    sig_j = math.sqrt(matrix[j][j])
	    entry = matrix[i][j]
	    entry = entry/(sig_i*sig_j)
	    entry = "%.2f"%(round(entry,2))
            #row = row + str( matrix[i,j] )
	    entry_str = str(entry)
            row = row + str( entry )            
            if not j == nbins-1:
                row = row + " & "
	row = row + "\\\\\n"
        output_file.write(row)

    output_file.write("\\bottomrule\n")
    output_file.write("\\end{tabular}\n")
    output_file.write("\\label{tab:bootstrap_statcorrelation_" + channel + "}\n")
    output_file.write("}\n")

    output_file.write("\\end{table}\n")
    output_file.close()
    print "bootstrap correlation table printed to"
    print output_file
    return

observables = []
if channel == "sinlepton":
    if nvar == 1:
	observables = ["ph_pt"]
    else:
	observables = ["ph_pt", "ph_eta", "dR_lep_ph"]
else:
    if nvar == 1:
	observables = ["ph_pt"]
    else:
	observables = ["ph_pt", "ph_eta", "dR_lep_ph", "dEta_lep", "dPhi_lep"]

dimension = 0
binnum_lo = []
binnum_hi = []
nominal_histograms = []
for obs in observables:
    obsname = obs
    input_file = TFile("./Results_Step6/"+obsname + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
    nominal_histogram = input_file.Get(obsname + "_" + truth_level + "_bayes_bootstrap_nominal_1").Clone(uh.id_generator())
    nominal_histogram = format_histogram(hist=nominal_histogram, lumi=lumi, normalise=normalise, diff_index=-1)
    binnum_lo.append(dimension+1)
    dimension += nominal_histogram.GetNbinsX()
    binnum_hi.append(dimension)
    nominal_histograms.append(nominal_histogram)

print "calculate average matrix"
bootstrap_average = []
obsindex = 0
for bin_x in range(1, dimension+1):
    bin_obs_x = 0
    if ((bin_x <= binnum_hi[obsindex]) and (bin_x >= binnum_lo[obsindex])):
	bin_obs_x = bin_x - binnum_lo[obsindex] + 1
    else: 
	obsindex += 1
	bin_obs_x = bin_x - binnum_lo[obsindex] + 1

    bootstrap_average.append(0)
    for bs in range(1, nbs+1):
	obs = observables[obsindex]
	obsname = obs
	input_file = TFile("./Results_Step6/"+obsname + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
        tmp_bootstrap_histogram = input_file.Get(obsname + "_" + truth_level + "_bayes_bootstrap_nominal_"+str(bs)).Clone(uh.id_generator())
        tmp_bootstrap_histogram = format_histogram(hist=tmp_bootstrap_histogram, lumi=lumi, normalise=normalise, diff_index=-1)
	if (bs == 1):
	    bootstrap_average[bin_x-1] = 0

	if debug == True:
	    print "before", bootstrap_average[bin_x-1] 

    	bootstrap_average[bin_x-1] = bootstrap_average[bin_x-1] + tmp_bootstrap_histogram.GetBinContent(bin_obs_x)
	if debug == True:
	    print "bin_x", bin_x, "obsindex", obsindex, "bin_obs_x", bin_obs_x
	    print "after", bootstrap_average[bin_x-1]

print ""
for bin_x in range(1, dimension+1):
    bootstrap_average[bin_x-1] = bootstrap_average[bin_x-1]/nbs
    if (bin_x <= 2) and debug:
	print "content", bootstrap_average[bin_x-1]

bootstrap_covariance_matrix = [[0 for x in range(dimension)] for y in range(dimension)] 
for bs in range(1, nbs+1):
    print "bs", bs

    obsindex_x = 0
    for bin_x in range(1, dimension+1):
	bin_obs_x = 0
	if ((bin_x <= binnum_hi[obsindex_x]) and (bin_x >= binnum_lo[obsindex_x])):
	    bin_obs_x = bin_x - binnum_lo[obsindex_x] + 1
	else: 
	    obsindex_x += 1
	    bin_obs_x = bin_x - binnum_lo[obsindex_x] + 1
	
	obsindex_y = 0
	for bin_y in range(1, dimension+1):
	    bin_obs_y = 0
	    if ((bin_y <= binnum_hi[obsindex_y]) and (bin_y >= binnum_lo[obsindex_y])):
		bin_obs_y = bin_y - binnum_lo[obsindex_y] + 1
	    else: 
		obsindex_y += 1
		bin_obs_y = bin_y - binnum_lo[obsindex_y] + 1

	    obsname_x = observables[obsindex_x]
	    obsname_y = observables[obsindex_y]
	    input_file_x = TFile("./Results_Step6/"+obsname_x + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
	    input_file_y = TFile("./Results_Step6/"+obsname_y + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
	    tmp_bootstrap_histogram_x = input_file_x.Get(obsname_x + "_" + truth_level + "_bayes_bootstrap_nominal_" + str(bs)).Clone(uh.id_generator())
	    tmp_bootstrap_histogram_x = format_histogram(hist=tmp_bootstrap_histogram_x, lumi=lumi, normalise=normalise, diff_index=-1)
	    tmp_bootstrap_histogram_y = input_file_y.Get(obsname_y + "_" + truth_level + "_bayes_bootstrap_nominal_" + str(bs)).Clone(uh.id_generator())
	    tmp_bootstrap_histogram_y = format_histogram(hist=tmp_bootstrap_histogram_y, lumi=lumi, normalise=normalise, diff_index=-1)
	    if (bs == 1):
		bootstrap_covariance_matrix[bin_x-1][bin_y-1] = 0

	    if (bin_x <= 2 and bin_y <= 2) and debug:
		print "matrix bin",bin_x-1,bin_y-1
		print "matrix last time", bootstrap_covariance_matrix[bin_x-1][bin_y-1] 

	    if (bin_x <= 2 and bin_y <= 2) and debug:
		print "hist index",obsindex_x,obsindex_y
		print "hist bin index", bin_obs_x,bin_obs_y
		print "hist bin content", tmp_bootstrap_histogram_x.GetBinContent(bin_obs_x),tmp_bootstrap_histogram_y.GetBinContent(bin_obs_y)
		print "av",bootstrap_average[bin_x-1],bootstrap_average[bin_y-1]

	    toadd = (tmp_bootstrap_histogram_x.GetBinContent(bin_obs_x)-bootstrap_average[bin_x-1])*(tmp_bootstrap_histogram_y.GetBinContent(bin_obs_y)-bootstrap_average[bin_y-1])
    	    bootstrap_covariance_matrix[bin_x-1][bin_y-1] += toadd

	    if (bin_x <= 2 and bin_y <= 2) and debug:
		print "to add", toadd
		print "new matrix bin",bootstrap_covariance_matrix[bin_x-1][bin_y-1] 

for bin_x in range(0, dimension):
    for bin_y in range(0, dimension):
        bootstrap_covariance_matrix[bin_x][bin_y] =  bootstrap_covariance_matrix[bin_x][bin_y]/nbs

if save == True:
    print_covariance_matrix(bootstrap_covariance_matrix, nominal_histograms, "./Results_Step6/")
    print_correlation_matrix(bootstrap_covariance_matrix, nominal_histograms, "./Results_Step6/")
