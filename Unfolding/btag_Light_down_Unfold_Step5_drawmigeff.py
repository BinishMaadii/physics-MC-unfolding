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
do_leptonSF_EL_SF_Isol_UP   = False
do_leptonSF_EL_SF_Isol_DOWN = False
do_muRUp 		    = False
do_muRDn 		    = False
do_muFUp		    = False
do_muFDn		    = False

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


if not (do_pileup_UP or do_pileup_DOWN or do_photonSF_effIso_UP or do_photonSF_effIso_DOWN or do_photonSF_ID_UP or do_photonSF_ID_DOWN or do_jvt_UP or do_jvt_DOWN or do_leptonSF_EL_SF_Reco_UP or do_leptonSF_EL_SF_Reco_DOWN or do_leptonSF_EL_SF_ID_UP or do_leptonSF_EL_SF_ID_DOWN or do_leptonSF_EL_SF_Isol_UP or do_leptonSF_EL_SF_Isol_DOWN or do_muRUp or do_muRDn or do_muFUp or do_muFDn) :
    syst = "_"

def draw_eff_plots(pdf, nominal, truth, migration, obs, level):

    		from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    		import os
   		import sys

    		TH1D.SetDefaultSumw2()
    		gROOT.SetBatch(True)

    		dir_path = "Results"+syst+"Step5"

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
    		print("Problem is not understood = " + str (pdf))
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
    			text_box = "ejets"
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
    		eff_fout = TFile("eff_fout" + str(syst)  + str("bTagSF_DL1r_77_eigenvars_Light_DOWN_index") + str(pdf) + str(hist_name) + ".root","RECREATE");
#    eff_fout = TFile("eff_fout.root" ,"RECREATE")
    		eff_fout.cd()
   		proYnew.Write("truth_distribution_"+str(pdf))
   		migration.Write("mig_matr_"+str(pdf))
    		new_efficiency.Write("efficiency_"+str(pdf))
    		new_oneMinusfout.Write("oneMinusfout_"+str(pdf))
    		gROOT.cd()
    		eff_fout.Close()

    		if channel == "sinlepton":
			chan_name = "ljets"
    		if channel == "dilepton":
			chan_name = "ll"
    		c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".pdf")
    		c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".eps")
#    c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".png")
    		c1.Print(dir_path + "/" + level + "_eff_" + str(hist_name) + "_" + chan_name+".C")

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
    for pdf in range(1, 4):
        train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full") #Nominal_ljet_truth_full_weighted_all_ttgamma_nominal")
        train_reco       = unfolding_train_file.Get("hvar_emuch_rec_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index"+str(pdf))  # hvar_emuch_rec_min_dRly_tty_pdfweights_full_weighted_PDF65
        migration_matrix = unfolding_train_file.Get("hvar_emuch_migmtx_"+hist_name+"_full_weighted_bTagSF_DL1r_77_eigenvars_Light_DOWN_index"+str(pdf)) #  hvar_emuch_migmtx_ph_pt_tty_pdfweights_full_weighted_PDF65
        draw_eff_plots(pdf, train_reco, train_truth, migration_matrix, obs, unfold_level)


###-- Piece of steering code that actually runs the unfolding --###
for obs in observables:
     hist_name = obs.name
     if obs.name == "dR_lep_ph": hist_name = "ph_dRly"
     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/UnfoldInputs/unfoldinputs/build/PL4_emu_mc16ade_ttgamma_nominal.root", "READ")
#     unfolding_train_file  = TFile("/afs/cern.ch/user/j/jmeshrek/workspace/UnfoldInputs/unfoldinputs/build/03_09_19/PL5_emu_mc16ade_ttgamma_nominal_emuonly.410389.root", "READ")
     if do_particle:
        doplot(obs, "particle")
     if do_parton:
        doplot(obs, "parton")
