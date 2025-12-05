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
normalised = config.normalise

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

def GetPDFResults(obs, input_file, truth_level, normalise, diff_index):
  
    variations = [
    "PDF1", "PDF2", "PDF3", "PDF4", "PDF5", "PDF6", "PDF7", "PDF8", "PDF9", "PDF10", "PDF11", "PDF12", "PDF13", "PDF14", "PDF15", "PDF16", "PDF17", "PDF18", "PDF19", "PDF20", "PDF21", "PDF23", "PDF24", "PDF25", "PDF26", "PDF27", "PDF28", "PDF29", "PDF30", "PDF31", "PDF32", "PDF34", "PDF35", "PDF36", "PDF37", "PDF38", "PDF39", "PDF40", "PDF41", "PDF42", "PDF43", "PDF45", "PDF46", "PDF47", "PDF48", "PDF49", "PDF50", "PDF51", "PDF52", "PDF53", "PDF54", "PDF56", "PDF57", "PDF58", "PDF59", "PDF60", "PDF61", "PDF62", "PDF63", "PDF64", "PDF65", "PDF67", "PDF68", "PDF69", "PDF70", "PDF71", "PDF72", "PDF73", "PDF74", "PDF75", "PDF76", "PDF78", "PDF79", "PDF80", "PDF81", "PDF82", "PDF83", "PDF84", "PDF85", "PDF86", "PDF87", "PDF89", "PDF90", "PDF91", "PDF92", "PDF93", "PDF94", "PDF95", "PDF96", "PDF97", "PDF98", "PDF100", "PDF101", "PDF102", "PDF103", "PDF104", "PDF105", "PDF106", "PDF107", "PDF108"
    ]
    dummy_PDF_unfolded_hist = input_file.Get(obs.name + "_parton_bayes_asimov_PDF1_tty_nominal_Wty")   
    list_all_bins = [[] for _ in range(dummy_PDF_unfolded_hist.GetNbinsX()+1)] 
    #loop over all PDFs
    for entry in variations:
       tmp_PDF_unfolded      = input_file.Get(obs.name + "_parton_bayes_asimov_" + entry + "_tty_nominal_Wty")
       #loop over all bins
       for i in range(dummy_PDF_unfolded_hist.GetNbinsX()+1): 
           list_all_bins[i].append(tmp_PDF_unfolded.GetBinContent(i))
    print "finished!"
    list_all_bins_numpy= np.asarray(list_all_bins)
#    list_all_bins_bin16 = list_all_bins_numpy[16].std()
#    print("list_all_bins_numpy[16]",list_all_bins_numpy[16])
#    print("bin16: ", list_all_bins_bin16) 
    
    #Saving hist
    new_hist = dummy_PDF_unfolded_hist.Clone()
    for i in range(dummy_PDF_unfolded_hist.GetNbinsX()+1):
        new_hist.SetBinContent(i, list_all_bins_numpy[i].std())
    output_file = TFile("./Results_Step1/" + obs.name + "_ttyPDF_" + channel + "_"+str(n_iter) + "itr.root", "RECREATE")
    output_file.cd()
    new_hist.Write(obs.name + "_parton_bayes_asimov_PDF_tty_nominal_Wty_stdDev")
    output_file.Close() 

#############################################
###               MAIN LOOP               ###
#############################################

### truth input file and the alternative modellings , were needed! ##
### needed if oyu coose to vary the truth i.e., follow a different procedure for estimating the systematics if the its signal modelling systematics

for obs in observables:

    if debug:
        print "Running on Variable :",obs.name

    input_file = TFile("./Results_Step1/"+obs.name + "_data_" + channel+ "_"+str(n_iter)+"itr.root",  "READ")
    gROOT.cd()

    if do_particle:
            GetPDFResults(obs=obs, input_file=input_file, truth_level="particle", normalise=normalised, diff_index=-1)
    if do_parton:
            GetPDFResults(obs=obs, input_file=input_file, truth_level="parton", normalise=normalised, diff_index=-1)
    input_file.Close()

