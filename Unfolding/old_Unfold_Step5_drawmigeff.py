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
#    if obs.name == "ph_eta":
#	hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
	hist_name = "ph_drlph"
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
        train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_again_all_ttgamma_nominal")
        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_again_ttgamma_nominal") 
        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_ttgamma_nominal")
        allgenerated = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_again_all_ttgamma_nominal")
#	allgenerated = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_allgenerated_full_weighted_ttgamma_nominal")  h_ph_ptNominal_ljet_truth_full_weighted_again_all_ttgamma_nominal
        norm_mig = unfolding_train_file.Get("h2_"+hist_name+"RecoNormalized_ll_full_weighted_ttgamma_nominal")

#        train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_"+chan_name+"_truth_full_weighted_ttgamma_nominal_emuonly.410389")
#        train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_"+chan_name+"_reco_full_weighted_ttgamma_nominal_emuonly.410389")
#        migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_"+chan_name+"_full_weighted_ttgamma_nominal_emuonly.410389")
        #train_truth      = unfolding_train_file.Get("h_"+hist_name+"Nominal_ljet_truth_full_weighted_ttgamma_nominal")
        #train_reco       = unfolding_train_file.Get("h_"+hist_name+"Nominal_ll_reco_full_weighted_ttgamma_nominal")
        #migration_matrix = unfolding_train_file.Get("h2_"+hist_name+"Nominal_ll_full_weighted_ttgamma_nominal")

    draw_migration_matrix(obs, migration_matrix, "Results_Step5_test/"+unfold_level+"_migmatrix_"+hist_name+"_"+chan_name)
    draw_eff_plots(train_reco, train_truth, allgenerated, migration_matrix, obs, unfold_level)
    draw_acceptance (train_truth, allgenerated, migration_matrix, obs, unfold_level)

def draw_acceptance(truth, allgen, norm_mig_mat ,obs, level):

    """ function to draw efficiency and efficiency plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import os
    import sys

    TH1F.SetDefaultSumw2()
    gROOT.SetBatch(True)
    dir_path = "EffPlots"
    if obs.name == "ph_pt":
        hist_name = "ph_pt"
    if obs.name == "ph_eta":
        hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
        hist_name = "dR_ph_lep"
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

    c5 = TCanvas("c","c", 0, 0, 600, 600)
    c5.SetLeftMargin(0.14)

#    truth.Draw("HIST")
#    allgen.Draw("PE HIST SAME")

#    projectionY = migration.ProjectionY()

#    uh.divide_by_bin_width(truth,1)
#    uh.divide_by_bin_width(allgen,1)
    proYnew = truth.Clone()
    for bin_y in range(1, truth.GetNbinsX()+1):
        if not(truth.GetBinContent(bin_y) ==0):
            proYnew.SetBinContent(bin_y, truth.GetBinContent(bin_y))
            proYnew.SetBinError(bin_y, truth.GetBinError(bin_y))
    acceptance = proYnew.Clone("acceptance")
    acceptance.Divide(allgen)
    SetOwnership(acceptance,0)


    new_acceptance = TH1F()
    new_acceptance = TH1F(acceptance.GetName() + "_new", ";" + acceptance.GetXaxis().GetTitle() + ";" + acceptance.GetXaxis().GetTitle(),\
                      acceptance.GetNbinsX(), 0., acceptance.GetNbinsX())
    for bin_x in range(1, acceptance.GetNbinsX()+1):
        new_acceptance.SetBinContent(bin_x, acceptance.GetBinContent(bin_x))
        print(bin_x, acceptance.GetBinContent(bin_x))
        new_acceptance.SetBinError(bin_x, acceptance.GetBinError(bin_x))

    new_acceptance.Draw("PE")
    c5.Print(dir_path + "/" + level + "_acceptance_" + str(hist_name) + ".pdf")
#    truth.Draw("HIST")
    new_acceptance.SetDirectory(0)
    #unfolding_train_file.Close()
    outHistFile = TFile("outHistFile.root" ,"RECREATE")
    outHistFile.cd()
    proYnew.Write("truth_distribution")
    norm_mig_mat.Write("normalized_mig")
    new_acceptance.Write("acceptancehist")
    gROOT.cd()
    outHistFile.Close()
print("acceptance is finished")
def draw_eff_plots(nominal, truth, allgen ,migration, obs, level):

    """ function to draw efficiency and efficiency plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import os
    import sys

    TH1F.SetDefaultSumw2()
    gROOT.SetBatch(True)

    dir_path = "Results_Step5_test"

    if obs.name == "ph_pt":
	hist_name = "ph_pt"
    if obs.name == "ph_eta":
	hist_name = "ph_eta"
    if obs.name == "dR_lep_ph":
	hist_name = "dR_ph_lep"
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



#
#    ##uh.divide_by_bin_width(nominal,1)
#    #uh.divide_by_bin_width(truth,1)
#    projectionXY = migration.ProjectionY()  #Npart_reco
#    ##uh.divide_by_bin_width(projectionX,1)
#    projectionXnew = truth.Clone()
#    for bin_x in range(1, projectionXY.GetNbinsX()+1):
#       if not(projectionXY.GetBinContent(bin_x) ==0):
#            projectionXnew.SetBinContent(bin_x, projectionXY.GetBinContent(bin_x))
#            projectionXnew.SetBinError(bin_x, projectionXY.GetBinError(bin_x))
#
#    oneMinusfout = projectionXnew.Clone("oneMinusfout")
##    oneMinusfout.Divide(nominal)  #nominal is Nreco
#    


    proYnew = truth.Clone()
    for bin_y in range(1, truth.GetNbinsX()+1):
        if not(truth.GetBinContent(bin_y) ==0):
            proYnew.SetBinContent(bin_y, truth.GetBinContent(bin_y))
            proYnew.SetBinError(bin_y, truth.GetBinError(bin_y))
    oneMinusfout = proYnew.Clone("oneMinusfout")
#    acceptance.Divide(allgen)
#    SetOwnership(oneMinusfout,0)
#    new_acceptance = TH1F()
#    new_acceptance = TH1F(acceptance.GetName() + "_new", ";" + acceptance.GetXaxis().GetTitle() + ";" + acceptance.GetXaxis().GetTitle(),\
#                      acceptance.GetNbinsX(), 0., acceptance.GetNbinsX())
#    for bin_x in range(1, acceptance.GetNbinsX()+1):
#        new_acceptance.SetBinContent(bin_x, acceptance.GetBinContent(bin_x))
#        print(bin_x, acceptance.GetBinContent(bin_x))
#        new_acceptance.SetBinError(bin_x, acceptance.GetBinError(bin_x))


    oneMinusfout.Divide(allgen)
    SetOwnership(oneMinusfout,0)

    projectionY = migration.ProjectionY()
    #uh.divide_by_bin_width(projectionY,1)
    projectionYnew = truth.Clone()
    for bin_y in range(1, projectionY.GetNbinsX()+1):
        if not(projectionY.GetBinContent(bin_y) ==0):
            projectionYnew.SetBinContent(bin_y, projectionY.GetBinContent(bin_y))
            projectionYnew.SetBinError(bin_y, projectionY.GetBinError(bin_y))
    efficiency = projectionYnew.Clone("efficiency")
    efficiency.Divide(nominal)
    SetOwnership(efficiency,0)

    new_efficiency = TH1D()
    new_efficiency = TH1D(efficiency.GetName() + "_new", ";" + efficiency.GetXaxis().GetTitle() + ";" + efficiency.GetXaxis().GetTitle(),\
                      efficiency.GetNbinsX(), 0., efficiency.GetNbinsX())
    for bin_x in range(1, efficiency.GetNbinsX()+1):
#        new_efficiency.SetBinContent(bin_x, (efficiency.GetBinContent(bin_x))/efficiency.GetNbinsX())
	print (bin_x, efficiency.GetBinContent(bin_x))
	new_efficiency.SetBinContent(bin_x, efficiency.GetBinContent(bin_x))
	#print(math.sqrt((efficiency.GetBinError(bin_x) * efficiency.GetBinError(bin_x)  ) /(efficiency.GetBinContent(bin_x) * efficiency.GetBinContent(bin_x))))
        new_efficiency.SetBinError(bin_x, efficiency.GetBinError(bin_x))
#        new_efficiency.SetBinError(bin_x, math.sqrt((efficiency.GetBinError(bin_x) * efficiency.GetBinError(bin_x)  ) /(efficiency.GetBinContent(bin_x) * efficiency.GetBinContent(bin_x))))

    new_oneMinusfout = TH1D()
    new_oneMinusfout = TH1D(oneMinusfout.GetName() + "_new", ";" + oneMinusfout.GetXaxis().GetTitle() + ";" + oneMinusfout.GetXaxis().GetTitle(),\
                      oneMinusfout.GetNbinsX(), 0., oneMinusfout.GetNbinsX())
    print("on_minus_fout")
    for bin_x in range(1, oneMinusfout.GetNbinsX()+1):
        new_oneMinusfout.SetBinContent(bin_x, oneMinusfout.GetBinContent(bin_x))
        print(bin_x, oneMinusfout.GetBinContent(bin_x))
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
    new_efficiency.SetLineColor(30)
    new_efficiency.SetMarkerColor(30)
    new_efficiency.SetMarkerSize(2)
    new_efficiency.SetMarkerStyle(22)
    new_efficiency.GetYaxis().SetRangeUser(0,1.4) # it was 1.5 
    for bin_x in range(1, truth.GetNbinsX()+1):
        new_efficiency.GetXaxis().SetBinLabel(bin_x, "")
    new_efficiency.Draw()
#    new_efficiency.Draw("PE HIST")
#    uh.divide_by_bin_width(new_efficiency,1.)
    for bin_x in range(1, new_efficiency.GetNbinsX()+1):
#        new_efficiency.SetBinContent(bin_x, (efficiency.GetBinContent(bin_x))/efficiency.GetNbinsX())
        print (bin_x, new_efficiency.GetBinContent(bin_x))
   
    new_efficiency.Draw("PE HIST  SAME")
   

#    uh.divide_by_bin_width(new_oneMinusfout,1)
    new_oneMinusfout.SetLineWidth(3)
    new_oneMinusfout.SetLineColor(9)
    new_oneMinusfout.SetMarkerColor(9)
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
    legend.SetNColumns(2) # it was 2
    legend.SetTextFont(42)
    legend.AddEntry(new_oneMinusfout,   "Efficiency",           "LP")
    legend.AddEntry(new_efficiency, "1-f_{out}",           "LP")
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

    eff_fout = TFile("eff_fout_test.root" ,"RECREATE")
    eff_fout.cd()
    new_efficiency.Write("oneMinusfout")
    new_oneMinusfout.Write("efficiency")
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
    AtlasStyle.SetPaintTextFormat(".2f") # it was 0.3f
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
	    #print(bincontent)
	    if (math.fabs(bincontent) < 0.01):
		bincontent = 0.0
            new_matrix.SetBinContent(bin_x, bin_y, bincontent)
            new_matrix.GetYaxis().SetBinLabel(bin_y, "")
    matrixplot = TFile("matrixplot.root" ,"RECREATE")
    matrixplot.cd()
    new_matrix.Write("matrix")
    gROOT.cd()
    matrixplot.Close()    
    for bin_y in range(1, matrix.GetNbinsY()+1):
	norm = 0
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
#    matrixplot = TFile("matrixplot.root" ,"RECREATE")
#    matrixplot.cd()
#    migration.Write("matrix")
#    gROOT.cd()
#    matrixplot.Close()
    if matrix.GetNbinsX() < 13 and matrix.GetNbinsY() < 13:
        new_matrix.Draw("COLZ TEXT")
#        matrixplot.cd()
#        matrix.Write("migmatrix")
#        gROOT.cd()
    else:
        new_matrix.Draw("COLZ")
#        matrixplot.cd()
    #    new_matrix.Write("migmatrix")
#        gROOT.cd()
#    matrixplot.Close()
    t = TText();
    t.SetTextSize(0.03);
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

#    matrixplot = TFile("matrixplot.root" ,"RECREATE")
#    matrixplot.cd()
#    new_matrix.Write("matrix")
#    gROOT.cd()
#    matrixplot.Close()

    al.make_ATLAS_label(  0.18, 0.88,  1, c1, 0.04, " Simulation Internal")        
    al.make_ATLAS_string( 0.35, 0.825, al.CME_STRING, 0.04)    
    if channel == "sinlepton":
    	text_box = "Single lepton"
    else:
    	text_box = "ejets"
    al.make_ATLAS_string( 0.25, 0.78, text_box, 0.04)    
    
    c1.Print(name+".pdf")
#    c1.Print(name+".png")
    c1.Print(name+".eps")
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

#     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/debugging/unfoldinputs/build/PL5_emu_mc16ade_ttgamma_nominal_emuonly.410389.root", "READ")
#     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/John_Test_Code/unfoldinputs/build/PL5_emu_mc16ade_ttgamma_nominal_emuonly.410389.root", "READ")
     unfolding_train_file  = TFile("/afs/cern.ch/work/b/bbatool/private/nwork/UnfoldInputs/unfoldinputs/build/PL5_emu_mc16ade_ttgamma_nominal.root", "READ")

     if do_particle:
        doplot(obs, "particle")
     if do_parton:
        doplot(obs, "parton")
#outHistFile = TFile("outHistFile.root" ,"RECREATE")
#outHistFile.Close()
