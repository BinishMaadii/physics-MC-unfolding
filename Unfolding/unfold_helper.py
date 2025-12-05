"""
Helper functions for unfolding.
"""

from ROOT import gSystem,TH1,TColor,kOrange,kTeal,kGreen,kCyan,kMagenta,kOrange,TLegend,TLine,TCanvas,gROOT,TGraphAsymmErrors,TMultiGraph,TPad,SetOwnership
#comment out next 2 lines for batch jobs
print "Loading ",gSystem.Load("./RooUnfold/libRooUnfold.so")
print "loading ",gSystem.Load("./RooUnfold/libRooUnfold.rootmap")
import string
import random
import json
from array import array
import atlas_labels_13 as al
from atlas_labels_13 import *
from copy import deepcopy
from unfold_config import CHANNELS
from unfold_config import PREFIT
import unfold_config as config
normalise = config.normalise
channel = CHANNELS
use_prefit = PREFIT

TH1.SetDefaultSumw2()

###-- Formatting stuff --###
new_red_int    = int(3003)
new_red    = TColor(new_red_int,    204./255., 000./255., 000./255.)

#gROOT.GetColor(0).SetAlpha(0.)

sample_colors = {"single_top":62,
                 "diboson":5,
                 "fake":kMagenta+3,
                 "drell_yan":new_red_int,#95
                 "ztautau":new_red_int,
                 "background":35,
                 "zbb":kGreen-3,
                 "zcc":kCyan-3,
                 "ttV":kCyan,
                 "expected":0,
                 "data":0}

def id_generator(size=6, chars=string.ascii_uppercase + string.digits):

    """  Function to return random string of letters and numbers """

    return ''.join(random.choice(chars) for x in range(size))

def format_histogram(histogram, sample):

    """ Function to format a histogram, based on it's sample number """

    from ROOT import TH1D,kAzure,kViolet,kTeal,kOrange
    
    histogram.SetLineWidth(3)
    if "ttbar:PowhegPythia8" in sample:
        histogram.SetLineColor(1)
        histogram.SetMarkerColor(1)
    elif "ttbar:PowhegPythia6" in sample:
        histogram.SetLineColor(kAzure-3)
        histogram.SetMarkerColor(kAzure-3)
        histogram.SetLineStyle(2)
    elif "ttbar:Sherpa" in sample:
        histogram.SetLineColor(kViolet-3)
        histogram.SetMarkerColor(kViolet-3)
        histogram.SetLineStyle(2)        
    elif "ttbar:aMCNLOPythia8" in sample:
        histogram.SetLineColor(kTeal-5)
        histogram.SetMarkerColor(kTeal-5)
        histogram.SetLineStyle(2)
    elif "ttbar:PowhegHerwig7" in sample:
        histogram.SetLineColor(kOrange-3)
        histogram.SetMarkerColor(kOrange-3)
        histogram.SetLineStyle(2)
    elif "data" in sample:
        histogram.SetMarkerStyle(20)
        histogram.SetLineColorAlpha(28, 0.0)
    else:
        histogram.SetLineColor(sample_colors[sample])
        histogram.SetFillColor(sample_colors[sample])
    
    return histogram

def get_sample_name(name):

    new_name = "Unknown Sample"
    
    if name == "ttbar:PowhegPythia8":
        new_name = "Powheg Pythia 8"
    if name == "ttbar:PowhegPythia6":
        new_name = "Powheg Pythia 6"
    if name == "ttbar:Sherpa":
        new_name = "Sherpa 2.2.1"       
    if name == "ttbar:aMCNLOPythia8":
        new_name = "aMC@NLO Pythia8"
    if name == "ttbar:PowhegHerwig7":
        new_name = "Powheg Herwig 7"
    if name == "single_top":
        new_name = "Single top"
    if name == "fakes" or "fake" in name:
        new_name = "Fake lepton"
    if name == "diboson":
        new_name = "Diboson"
    if name == "drell_yan":
        new_name = "Drell-Yan (#tau#tau)"
    if name == "ttV":
        new_name = "t#bar{t}V"
    if name == "Data":
        new_name = "Data 2015 + 2016"
    return new_name


def reco_level_plots(observable, data_hist, ttbar_hists, background_hists = [], region_string = "", draw_ratio = False, luminosity = 36500.):

    """ Function to draw reco level plots """

    import atlas_labels as al
    from ROOT import TH1D, gROOT, TCanvas, THStack, TLegend, TPad, gStyle, gPad, TLine, kGray,SetOwnership

    ###-- Configure ATLAS Style --###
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

    ###-- Setup stacks and legends --###
    stack = THStack("stack", "stack")
    legend_x      = 0.60#0.65
    legend_y      = 0.90
    legend_width  = 0.28
    legend_height = 0.42#0.34
    legend = TLegend(legend_x, legend_y-legend_height, legend_x+legend_width, legend_y)
    legend.SetFillStyle(0)
    legend.SetLineColor(0)
    legend.SetTextFont(42)

    ###-- Setup total signal, stacks, legends etc--###
    format_histogram(data_hist, "data")
    background_hist = data_hist.Clone("background_total")
    background_hist.Reset()
    legend.AddEntry(data_hist, "Data", "P")
    for i in background_hists:
        format_histogram(i[0], i[1])
        background_hist.Add(i[0])
        stack.Add(i[0])
    for i in ttbar_hists:
        format_histogram(i[0], i[1])
        legend.AddEntry(i[0], get_sample_name(i[1]), "FL")
        i[0].Add(background_hist)

    for i in background_hists[::-1]:
        legend.AddEntry(i[0], get_sample_name(i[1]), "FL")

    expectation = ttbar_hists[0][0]
    expectation.GetXaxis().SetTitle(observable.reco_axis_name)
    expectation.GetYaxis().SetTitle("Events / Bin Width")
    if observable.log_y:
        expectation.SetMaximum(expectation.GetMaximum()*1000.)
        expectation.SetMinimum(expectation.GetMinimum()/10.)
    else:
        expectation.SetMinimum(0.)
        expectation.SetMaximum(expectation.GetMaximum()*2.0)

    ###-- Error Settigns --###
    stat_error = TH1D()
    stat_error.SetFillColor(14)
    stat_error.SetLineWidth(0)
    stat_error.SetLineColor(14)
    legend.AddEntry(stat_error, "Stat. error", "F")

    syst_error = TH1D()
    syst_error.SetFillColor(16)
    syst_error.SetLineWidth(0)
    syst_error.SetLineColor(16)
    legend.AddEntry(syst_error, "Stat. #oplus syst. error", "F")
    
    ###-- Now Draw Everything --###
    c1 = TCanvas()
    width  = 800
    height = 600
    if draw_ratio:
        height = 800
    c1 = TCanvas("c1", "", width, height)

    mainPad  = TPad("mainPad",  "centre", 0.0, 0.0, 1.0, 1.0)
    ratioPad = TPad("ratioPad", "null",   0.0, 0.0, 0.0, 0.0)
    mainPad.SetBottomMargin(0.15)
        
    if draw_ratio:
        mainPad  = TPad("mainPad", "top",    0.0, 0.26, 1.0, 1.00) 
        ratioPad = TPad("ratioPad","bottom", 0.0, 0.00, 1.0, 0.26) 
        mainPad.SetBottomMargin(0.01)
        ratioPad.SetTopMargin(0.02)
        ratioPad.SetBottomMargin(0.5)

    ###--- Main Pad --###
    mainPad.Draw()    
    mainPad.cd()

    print "Observable log y?",observable.log_y
    if observable.log_y:
        mainPad.SetLogy(True)
        if len(observable.bins) > 20 and (observable.bins_high - observable.bins_low) > 900.:
            mainPad.SetLogx(True)

    ###-- Format the baseline histogram for labels etc --###
    legend.SetTextSize(text_size*0.8/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    expectation.GetXaxis().SetLabelSize(text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    expectation.GetYaxis().SetLabelSize(text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    expectation.GetXaxis().SetTitleSize(text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    expectation.GetYaxis().SetTitleSize(text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    
    expectation.Draw("HIST")
    stack.Draw("HIST SAME")
    expectation.Draw("HIST SAME")
    for i in ttbar_hists:
        format_histogram(i[0], i[1])
        i[0].Draw("HIST SAME")
    
    data_hist.Draw("P SAME")
    legend.Draw("SAME")

    ###-- ATLAS Lables --###
    lumi_fb = luminosity/1000.0
    lumi_string = "#sqrt{s} = 13 TeV, " + str(round(lumi_fb, 1)) + " fb^{-1}"
    al.make_ATLAS_label(  0.20, 0.87,  1, mainPad, text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()), "Preliminary")
    al.make_ATLAS_string( 0.20, 0.80, lumi_string, text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    al.make_ATLAS_string( 0.20, 0.73, region_string, text_size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))

    c1.cd()
    if draw_ratio:
        
        ratioPad.Draw()
        ratioPad.cd()

        gROOT.cd()
        
        if len(observable.bins) > 20 and (observable.bins_high - observable.bins_low) > 900.:
            ratioPad.SetLogx(True)

        expectation.GetXaxis().SetLabelOffset(1.5)

        ratio_title = "Pred. / Data        "
        expected_clone = expectation.Clone("expected_temp_clone" + observable.name)
        expected_clone.Divide(data_hist)
        expected_clone.SetLineColor(1)
        expected_clone.SetMarkerSize(0)
        expected_clone.GetYaxis().SetRangeUser(0.71,1.29)       
        if "Control" in region_string:
            expected_clone.GetYaxis().SetRangeUser(0.41,1.59) 
        expected_clone.Draw("HIST")

        expected_clone.GetYaxis().SetTitle(ratio_title)
        expected_clone.GetYaxis().SetLabelSize(text_size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
        expected_clone.GetYaxis().SetTitleSize(text_size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
        expected_clone.GetYaxis().CenterTitle(1)
        expected_clone.GetYaxis().SetTitleOffset(0.51)
        expected_clone.GetYaxis().SetTitleColor(1)
        expected_clone.GetYaxis().CenterLabels(False)
        expected_clone.GetYaxis().SetNdivisions(003)        

        expected_clone.GetXaxis().SetLabelSize(text_size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
        expected_clone.GetXaxis().SetLabelSize(text_size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
        expected_clone.GetXaxis().SetTitleSize(0.18)
        expected_clone.GetXaxis().SetTitle(observable.reco_axis_name)
        expected_clone.GetXaxis().SetTitleOffset(1.25)

        if "jet_n" in observable.name:
            expected_clone.GetXaxis().SetNdivisions(005)
            expected_clone.GetXaxis().CenterLabels(True)
        line = TLine(expected_clone.GetXaxis().GetXmin(),1,expected_clone.GetXaxis().GetXmax(),1)
        line.SetLineWidth(2)
        line.SetLineStyle(2)
        line.Draw("SAME")

        # Commented this out because it deals with the weights due to Sumw2 -- Abby
        #expected_error = data_hist.Clone("expected_error" + expectation.GetName())
        #expected_error.Divide(data_hist)

        expected_error = data_hist.Clone("expected_error" + expectation.GetName())
        for bin_x in range(1,data_hist.GetNbinsX()+1):
            expected_error.SetBinContent(bin_x, 1.)
            x_low  = expected_error.GetXaxis().GetBinLowEdge(bin_x)
            x_high = expected_error.GetXaxis().GetBinUpEdge(bin_x)
            bin_width = abs(x_high - x_low)/1.
            bin_content = float(data_hist.GetBinContent(bin_x))*bin_width
            if bin_content == 0.0:
                expected_error.SetBinError(bin_x, 0.0)
            else:
                expected_error.SetBinError(bin_x, ((bin_content**0.5)/bin_content))
        expected_error.SetMarkerColor(kGray+1)
        expected_error.SetMarkerSize(0)
        expected_error.SetLineColor(1)
        expected_error.SetFillColor(kGray+1)
        expected_error.Draw("E2 SAME") #Draw("PE2 SAME")

        line.Draw("SAME")
        expected_clone.Draw("HIST SAME")

        ttbar_clones = []
        for i in ttbar_hists:
            new_hist = i[0].Clone("temp"+i[0].GetName())
            new_hist.Divide(data_hist)
            SetOwnership(new_hist, 0)
            new_hist.Draw("HIST SAME")
        
        expected_clone.SetLineWidth(3)
        expected_clone.SetLineColor(1)
        mainPad.RedrawAxis();
        ratioPad.RedrawAxis();

        c1.cd()
    c1.Draw()
    
    #################
    #mainPad.cd()
    #gPad.RedrawAxis();
    
    ##################

    region = "reco"
    if "Control" in region_string:
        region = "control"

    name = str("Plots/reco_level_" + observable.name + ".pdf")
    c1.Print(name)


def combine_histograms(histograms):

    """ Function to combined 1D histograms 

    for now this assumes we have histograms with equal binning
    """

    from ROOT import TH1D

    nbins = 0
    for hist in histograms:
        nbins = nbins + hist.GetNbinsX()

    new_histogram = TH1D("new_histogram"+histograms[0].GetName()+id_generator(),"",int(nbins),0.,nbins)

    bin_counter = 1
    for i in histograms:
        for bin_x in range(1, i.GetNbinsX()+1):
            new_histogram.SetBinContent(bin_counter, i.GetBinContent(bin_x))
            new_histogram.SetBinError(  bin_counter, i.GetBinError(bin_x))

            bin_counter = bin_counter + 1

    return new_histogram


def combine_migration(histograms, dimension):

    from ROOT import TH2D
    
    nbins_x = 0
    nbins_y = 0
    for i in range(0, dimension):
#        print "Dimension = ",dimension
#        print "Number of bins = ",histograms[i].GetNbinsX()
#        print "Name = ",histograms[i].GetName()
        nbins_x = nbins_x + histograms[i].GetNbinsX()
    nbins_y = nbins_x

#    print "Combine Migrations: NbinsX = ",nbins_x
    migration = TH2D("migration_test"+histograms[0].GetName()+id_generator(), "",int(nbins_x), 0., nbins_x,int(nbins_y), 0., nbins_y)

    bin_x_maps = []
    bin_x_counter = 1
    for i in range(0, dimension):
        for bin_x in range(1, histograms[i].GetNbinsX()+1):
            bin_x_maps.append([bin_x_counter, i, bin_x])
            bin_x_counter = bin_x_counter + 1

    for bin_x in range(1, migration.GetNbinsX()+1):
        for bin_y in range(1, migration.GetNbinsY()+1):

            x = bin_x_maps[bin_x-1][1]
            y = bin_x_maps[bin_y-1][1]

            histogram_index = (y * dimension) + x

            migration.SetBinContent( bin_x, bin_y, histograms[histogram_index].GetBinContent(bin_x_maps[bin_x-1][2],bin_x_maps[bin_y-1][2]))
            migration.SetBinError(   bin_x, bin_y, histograms[histogram_index].GetBinError(bin_x_maps[bin_x-1][2],bin_x_maps[bin_y-1][2]))            

    return migration

def get_histogram(obs, hist_type, dsid, syst, path, debug = False):

    """ write some info Jay """

    from ROOT import TFile, gROOT, TH1D

    variable = obs.name
    
    region = "nominal"
    if "control" in syst:
        region = "control_nominal"

    if dsid == "data":
        input_file = TFile(path + "/" + dsid + "/" + region + "_unfolding_input.root", "READ")
        assert input_file != 0, "Error: Could not open data file " + str(path + dsid + "/" + region + "_unfolding_input.root")

        gROOT.cd()
        if not obs.double_differential:
            hist = input_file.Get("h_em_reco_" + variable + "_nominal").Clone(id_generator())
            input_file.Close()
            return hist
        else:
            dimensions = len(obs.secondary_reco_projections)
            histograms = []
            for i in range(1, dimensions+1 ):
                hist = input_file.Get("h_em_reco_" + variable + "_" + str(i) + "_" + str(i) + "_nominal").Clone("h_em_reco_" + variable + "_data_" + str(i) + "_" + str(i))
                histograms.append(hist)
            input_file.Close()
            hist = combine_histograms(histograms)
            return hist
        
    elif ((hist_type == "reco") or (hist_type == "particle") or (hist_type == "parton")):
        file_name = path + "/" + dsid + "/" + syst + "_unfolding_input.root"
        syst_to_use = syst
        if "control" in syst:
            syst_to_use = syst.replace("control_","")
        if "_fake" in dsid:
            dsid_to_use = dsid.replace("_fake","")
            file_name = path + dsid_to_use + "/" + syst + "_fake_unfolding_input.root"
        input_file = TFile(file_name, "READ")
        gROOT.cd()
        if not obs.double_differential:
            hist = input_file.Get("h_em_" + hist_type + "_" + variable + "_" + syst_to_use).Clone(id_generator())
            input_file.Close()
            return hist
        else:
            dimensions = len(obs.secondary_reco_projections)
            histograms = []
            for i in range(1, dimensions + 1):
                hist = input_file.Get("h_em_" + hist_type + "_" + variable + "_" + str(i) + "_" + str(i) + "_" + syst_to_use).Clone(id_generator())
                histograms.append(hist)
            input_file.Close()
            hist = combine_histograms(histograms)
            return hist            

    elif (("reco_pseudo" in hist_type) or ("particle_pseudo" in hist_type) or ("parton_pseudo" in hist_type)):
        input_file = TFile(path + "/" + dsid + "_unfolding_input.root", "READ")
        gROOT.cd()
        number = hist_type[hist_type.find(":") + 1 :]
        if "even" in hist_type:
            number = hist_type[hist_type.find(":") + 1 :]
            
        new_hist_type = "reco"
        if "particle" in hist_type:
            new_hist_type = "particle"
        if "parton" in hist_type:
            new_hist_type = "parton"
            
        if not obs.double_differential:
            print "Getting hist", "h_em_", new_hist_type, variable, "_pseudo_", number, "_odd"
            hist = input_file.Get("h_em_" + new_hist_type + "_" + variable + "_pseudo_" + number + "_odd").Clone(id_generator())
            if "even" in hist_type:
                hist = input_file.Get("h_em_" + new_hist_type + "_" + variable + "_pseudo_" + number + "_even").Clone(id_generator())                
            input_file.Close()
            return hist
        else:
            dimensions = len(obs.secondary_reco_projections)
            histograms = []
            for i in range(0, dimensions):
                hist = input_file.Get("h_em_" + new_hist_type + "_" + variable + "_" + str(i+1) + "_" + str(i+1) + "_pseudo_" + number + "_odd").Clone(id_generator())
                if "even" in hist_type:
                    hist = input_file.Get("h_em_" + new_hist_type + "_" + variable + "_" + str(i+1) + "_" + str(i+1) + "_pseudo_" + number+ "_even").Clone(id_generator())        
                histograms.append(hist)
            input_file.Close()
            hist = combine_histograms(histograms)
            return hist    

    else:
        print "get_histogram: Unknown histogram type",hist_type

def getLists(hist):

    entries       = []
    errors        = []
    x_values      = []
    x_values_up   = []
    x_values_down = []

    for i in range(1, hist.GetNbinsX()+1):
        entries.append(hist.GetBinContent(i))
        errors.append(hist.GetBinError(i))
        x_values.append(hist.GetXaxis().GetBinCenter(i))
        x_values_up.append(hist.GetXaxis().GetBinUpEdge(i))
        x_values_down.append(hist.GetXaxis().GetBinLowEdge(i))
    return [entries, errors, x_values, x_values_up, x_values_down]



### nominal = has total size uncertainties 
### stat = nominal but with stat uncertainties
### data = regular data

def draw_on_pad(obs, data, stat, total, theory_curves, mainPad, ratioPad, index, canvas, name):

    """ Function to draw results on a pad """

    canvas.cd()

    stat_colour = kOrange-3
    syst_colour = kOrange-2
    size = 22.

    variable = obs.name
    title_x  = obs.latex_name
    title_y  = "xsec"    
    if "normalise" in name:
        title_y = "#frac{1}{#sigma} #upoint "+title_y        

    graph_stat = stat.GetTGraph(obs=obs, index=index) ###-- central values with stat only uncertainty ---###
    graph_stat.SetMarkerSize(1.3)
    graph_stat.SetFillColor(stat_colour)
    graph_stat.SetLineColor(0)
    SetOwnership(graph_stat, 0)

    graph_all = total.GetTGraph(obs=obs, index=index) ###-- central values with full stat + syst --###
    graph_all.SetMarkerColor(0)
    graph_all.SetFillColor(syst_colour)
    graph_all.SetLineColor(0)
    graph_all.SetMarkerSize(0)
    SetOwnership(graph_all, 0)

    graph_points = data.GetTGraph(obs=obs, index=index) ###-- central values with full stat + syst --###
    graph_points.SetMarkerColor(1)
    graph_points.SetFillColor(stat_colour)
    graph_points.SetLineColor(0)
    graph_points.SetMarkerSize(1.3)
    SetOwnership(graph_points, 0)    

    multi_graph_main    = TMultiGraph()
    multi_graph_main_mc = TMultiGraph()
    SetOwnership(multi_graph_main, 0)   
    SetOwnership(multi_graph_main_mc, 0)    

    multi_graph_main.Add(graph_all)
    multi_graph_main.Add(graph_stat)

    legend = TLegend(0.50, 0.60, 0.75, 0.90)    
    legend.SetFillColor(0)
    legend.SetLineColor(0)
    legend.AddEntry(graph_stat,   "Data",              "P")
    legend.AddEntry(graph_stat,   "Stat.",             "FE")
    legend.AddEntry(graph_all,    "Stat #oplus Syst.", "FE")
    SetOwnership(legend, 0)   

    for curve in theory_curves:
        graph = curve.GetTGraph(obs=obs, index=index)
        graph.SetLineColor(4)
        graph.SetLineStyle(2)
        graph.SetMarkerSize(0)
        graph.SetMarkerColor(4)
        SetOwnership(graph, 0)
        multi_graph_main_mc.Add(graph) 
        legend.AddEntry(graph, curve.name, "L")   

    multi_graph_main.Add(graph_points) ### ensures data points on top of MC
        
    #mainPad.Draw()    
    mainPad.cd()

    ###-- Draw main part of plot --###
    legend.SetTextSize(size/(mainPad.GetWh()*mainPad.GetAbsHNDC()))  ### Set sizes here... should be 22 but make it a little smaller since its quite busy
    
    multi_graph_main.Draw("A E2 P")
    multi_graph_main_mc.Draw("L")

    multi_graph_main.SetMaximum(data.GetMaximum()*1.2)
    multi_graph_main.SetMinimum(data.GetMinimum()*0.8)    
    multi_graph_main.GetXaxis().SetLabelSize(0.)

    size = 26. #22.
    multi_graph_main.GetYaxis().SetLabelSize(size*1.40/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    multi_graph_main.GetYaxis().SetTitleSize(size*1.40/(mainPad.GetWh()*mainPad.GetAbsHNDC()))
    #multi_graph_main.GetXaxis().SetRangeUser(0., xvalues[len(xvalues)-1] + xvalues_up[len(xvalues)-1])
    multi_graph_main.GetYaxis().SetTitle(title_y)
    #multi_graph_main.GetYaxis().SetTitleOffset(1.0)
    offset = 0.9
    multi_graph_main.GetYaxis().SetTitleOffset(offset)

    if obs.log_y:
        mainPad.SetLogy(True)

    lumi_string = "#sqrt{s} = 13 TeV, 35.6 fb^{-1}"
    #legend_title = "Fiducial phase-space"
    legend_title = ""    

    font_size = 1.40*size/(mainPad.GetWh()*mainPad.GetAbsHNDC())
    if index == 0:
        al.make_ATLAS_label(  0.20, 0.87,  1, mainPad,  font_size, "    Preliminary")    
        al.make_ATLAS_string( 0.20, 0.78, lumi_string,  font_size)   
        al.make_ATLAS_string( 0.55, 0.87, legend_title, font_size) 

    if index == len(obs.secondary_reco_projections)-1:
        legend.Draw("SAME")

    ###-- Now draw ratio pad --###
    canvas.cd()
    #ratioPad.Draw()


    stat.ScaleResult(data.hist)
    ratio_stat = stat.GetTGraph(obs=obs, index=index) ###-- central values with stat only uncertainty ---###
    ratio_stat.SetMarkerSize(1.3)
    ratio_stat.SetFillColor(stat_colour)
    ratio_stat.SetLineColor(0)

    total.ScaleResult(data.hist)
    ratio_all = total.GetTGraph(obs=obs, index=index) ###-- central values with full stat + syst --###
    ratio_all.SetMarkerColor(0)
    ratio_all.SetFillColor(syst_colour)
    ratio_all.SetLineColor(0)
    ratio_all.SetMarkerSize(0)

    multi_graph_ratio    = TMultiGraph()
    multi_graph_ratio_mc = TMultiGraph()
    SetOwnership(multi_graph_ratio, 0)       
    SetOwnership(multi_graph_ratio_mc, 0) 

    multi_graph_ratio.Add(ratio_all)
    multi_graph_ratio.Add(ratio_stat)
    
    for curve in theory_curves:

        curve.ScaleResult(data.hist)
        graph = curve.GetTGraph(obs=obs, index=index)
        SetOwnership(graph, 0)
        multi_graph_ratio_mc.Add(graph)

    #ratioPad.Draw()
    ratioPad.cd() ###-- This is causing all sorts of trouble! --###        

    
    multi_graph_ratio.Draw("A E2")
    multi_graph_ratio.SetMaximum(1.25)
    multi_graph_ratio.SetMinimum(0.75)
    multi_graph_ratio.Draw("A E2")
    multi_graph_ratio.GetXaxis().SetLabelSize(size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
    multi_graph_ratio.GetYaxis().SetLabelSize(size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
    multi_graph_ratio.GetYaxis().SetNdivisions(003)
    if index == len(obs.secondary_reco_projections)-1:
        multi_graph_ratio.GetXaxis().SetTitle(title_x)
    else:
        multi_graph_ratio.GetXaxis().SetTitle("")
    multi_graph_ratio.GetXaxis().SetTitleSize(size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
    multi_graph_ratio.GetXaxis().SetTitleOffset(1.2)
    multi_graph_ratio.GetYaxis().SetTitle("Pred. / Data")
    multi_graph_ratio.GetYaxis().SetTitleSize(size/(ratioPad.GetWh()*ratioPad.GetAbsHNDC()))
    multi_graph_ratio.GetYaxis().SetTitleOffset(0.2/0.45)
    multi_graph_ratio.GetYaxis().CenterTitle()
    #multi_graph_ratio.GetXaxis().SetRangeUser(0., list_of_xvalues[len(list_of_xvalues)-1] + list_of_xvalues_up[len(list_of_xvalues)-1])

    multi_graph_ratio_mc.Draw("L")

    ratioPad.RedrawAxis()
    canvas.cd()



def draw_results_plot(obs, data, stat, total, name, extra_theory_curves):
    
    gROOT.SetBatch(True)

    """ Function to draw results plots """

    ###-- Let's work out how many pads we're going to need --###
    number_of_pads = 1
    if obs.double_differential:
        number_of_pads = len(obs.secondary_reco_projections)

    ###-- Now let's build out canvas and divide it up --###
    width  = 800*number_of_pads
    height = 800

    c1 = TCanvas("canvas" + obs.name + id_generator(), "", width, height)
    pads = [] ###-- [main_pad, ratio1, ratio2...etc] --###

    for i in range(0, number_of_pads):
        x_low  = (1./number_of_pads)*i
        x_high = (1./number_of_pads)*i + (1./number_of_pads)
        y_low  = 0.
        y_high = 1.
        mainPad = TPad("mainPad_"+str(i), "", x_low, 0.35, x_high, 1.00)
        mainPad.SetBottomMargin(0.00)

        if not i == 0:
            mainPad.SetLeftMargin(0.00)
        if not i == number_of_pads -1:
            mainPad.SetRightMargin(0.00)
        else:
            mainPad.SetRightMargin(0.05)

        mainPad.Draw()    
        mainPad.cd()
        c1.cd()   

        ratioPad = TPad("ratioPad_"+str(i), "", x_low, 0.00, x_high, 0.35)  
        ratioPad.SetTopMargin(0.0)
        ratioPad.SetBottomMargin(0.15/0.35)
        if not i == 0:
            ratioPad.SetLeftMargin(0.00)
        if not i == number_of_pads -1:
            ratioPad.SetRightMargin(0.00)
        else:
            ratioPad.SetRightMargin(0.05)
        ratioPad.Draw()
        ratioPad.cd()
        c1.cd()

        print "Drawing Index: ",i
        draw_on_pad(obs=obs, 
                    data=deepcopy(data), 
                    stat=deepcopy(stat), 
                    total=deepcopy(total), 
                    theory_curves=deepcopy(extra_theory_curves), 
                    mainPad=mainPad,
                    ratioPad=ratioPad,
                    canvas=c1,
                    index=i,
                    name=name)  


    c1.Print(name+"_.pdf") #name
    raw_input("WAIT")
    c1.Close()


def draw_systematic_plot(obs,
                         nominal,
                         systematics,
                         stat,
                         syst_up,
                         syst_down,
                         name,
                         normalised,
                         truth_level):

    """ Function to draw systematic results. """

    import atlas_labels as al
    from ROOT import TH1D, gROOT, TCanvas, THStack, TLegend, TPad, gStyle, gPad, TLine, kGray,SetOwnership, kOrange

    ###-- Configure ATLAS Style --###
    #gROOT.SetBatch(True)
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

    variable = obs.name

    nominal.Divide(nominal)
    nominal.SetMarkerSize(0)
    for i in range(0, nominal.GetNbinsX()):
        nominal.SetBinError(i, 0.0001)

    ###-- Need these to save the histograms of the sytematics --###
    systematics_up   = []
    systematics_down = []
    
    for i in systematics:

      #  error_up   = i[0].GetErrorList()[0]
      #  error_down = i[0].GetErrorList()[1]

      #  error_up   = [x * 0.01 for x in error_up]
      #  error_down = [x * 0.01 for x in error_down]        

      #  hist_up   = i[0].up.Clone(id_generator())
      #  hist_down = i[0].down.Clone(id_generator())

	hist_up = syst_up.Clone()
	hist_down = syst_Down.Clone()

        for entry in range(0, hist_up.GetNbinsX()+1):
            hist_up.SetBinContent(entry, error_up[entry])
            hist_down.SetBinContent(entry, error_up[entry])            

        ###-- Adding 1 to everything --###
        hist_up.Add(nominal)
        hist_down.Add(nominal)

       # for j in range(0, i[0].up.GetNbinsX()+1):
	for j in range(0, hist_up.GetNbinsX()+1):
            if hist_up.GetBinContent(j) == hist_down.GetBinContent(j):
                hist_down.SetBinContent(j,2. - hist_down.GetBinContent(j))

            hist_up.SetBinError(j, 0.0001)
            hist_down.SetBinError(j, 0.0001)            
        
        hist_up.SetLineColor(i[2])
        hist_down.SetLineColor(i[2])

        hist_up.SetMarkerColor(i[2])
        hist_down.SetMarkerColor(i[2])

        hist_up.SetMarkerSize(0)
        hist_down.SetMarkerSize(0)                

        hist_up.SetLineWidth(3)
        hist_down.SetLineWidth(3)

        hist_up.SetLineStyle(i[3])
        hist_down.SetLineStyle(i[3])

        systematics_up.append(hist_up)
        systematics_down.append(hist_down)

    stat.SetFillColor(kOrange-3)
    stat.Scale(0.01)
    stat.SetMarkerSize(0)
    stat.SetLineColor(0)    
    stat_up   = stat.Clone(id_generator())
    stat_down = stat.Clone(id_generator())

    syst_up.SetFillColor(kOrange-2)
    syst_up.Scale(0.01)
    syst_up.SetMarkerSize(0)
    syst_up.SetLineColor(0)    

    syst_down.SetFillColor(kOrange-2)
    syst_down.Scale(0.01)
    syst_down.SetMarkerSize(0)    
    
    for i in range(0, stat_up.GetNbinsX()+1):
        value = (stat_up.GetBinContent(i) *0.5) + 1
        stat_up.SetBinContent(i, value)
        stat_up.SetBinError(i, (value - 1.))

    for i in range(0, stat_down.GetNbinsX()+1):
        value = (2. - stat_down.GetBinContent(i))*0.5
        stat_down.SetBinContent(i, value)
        stat_down.SetBinError(i, abs(value - 1))

    for i in range(0, syst_up.GetNbinsX()+1):
        value = (syst_up.GetBinContent(i) *0.5) + 1
        syst_up.SetBinContent(i,value)
        syst_up.SetBinError(i,value -1)

    for i in range(0, syst_down.GetNbinsX()+1):
        value = (2 - syst_down.GetBinContent(i))*0.5
        syst_down.SetBinContent(i, value)
        syst_down.SetBinError(i, abs(value - 1))

    ###-- Setup axis lables for the plots --###
    title_x = obs.particle_axis_name
    if "parton" in truth_level:
        title_x = obs.parton_axis_name
    title_y = obs.cross_section_name
    if normalised:
        title_y = "#frac{1}{#sigma} #cdot " + title_x

    ###-- Setup canvas and pads --###
    width  = 800
    height = 600

    c1 = TCanvas("canvas" + variable + id_generator(), "", width, height)

    lumi_string = "#sqrt{s} = 13 TeV, 3.2 fb^{-1}"
    legend_title = "Fiducial phase-space"      

    #legend = TLegend(0.18, 0.75, 0.3, 0.93) ### Top Left configuration
    legend = TLegend(0.18, 0.23, 0.40, 0.43) ### Bottom Left configuration    
    legend.SetFillColor(0)
    legend.SetLineColor(0)
    legend.SetTextSize(0.04)

    #for counter in range(0, len(systematics_up) + 1):
    for counter in range(0, len(systematics_up)):        
        legend.AddEntry(systematics_up[counter], systematics[counter][1], "L")

    #legend2 = TLegend(0.35, 0.23, 0.55, 0.30)
    legend2 = TLegend(0.18, 0.72, 0.40, 0.80)    
    legend2.SetFillColor(0)
    legend2.SetLineColor(0)
    legend2.SetTextSize(0.04)
    legend2.AddEntry(stat_up, "Stat.", "F")
    legend2.AddEntry(syst_up, "Stat. #oplus Syst.", "F")

    nominal.GetYaxis().SetTitle("Fractional uncertainty size")
    nominal.GetXaxis().SetTitle(title_x)

    nominal.SetMaximum(1.52)
    nominal.SetMinimum(0.48)    
    nominal.Draw("LP")

    syst_up.Draw("E2 SAME")
    syst_down.Draw("E2 SAME")    
    stat_up.Draw("E2 SAME")
    stat_down.Draw("E2 SAME")   

    for counter in range(0, len(systematics_up)):        
        systematics_up[counter].Draw("LP SAME")
        systematics_down[counter].Draw("LP SAME")   

    if obs.double_differential:
        line_points = obs.get_boundary_points()
        for line in line_points:
            temp_line = TLine(line,nominal.GetMinimum(),line,nominal.GetMaximum())
            temp_line.SetLineColor(kGray)
            temp_line.SetLineWidth(2)
            temp_line.SetLineStyle(2)
            SetOwnership(temp_line, 0)
            temp_line.Draw("SAME")

    legend.Draw("SAME")
    legend2.Draw("SAME")

    c1.RedrawAxis()

    lumi_string = "#sqrt{s} = 13 TeV, 3.2 fb^{-1}"
    #make_ATLAS_label(  0.20, 0.87,  1, c1, 0.04, "Preliminary")
    #make_ATLAS_label(  0.20, 0.87,  1, c1, 0.04, "Preliminary")
    al.make_ATLAS_label(  0.20, 0.87,  1, c1, 0.04, "")        
    al.make_ATLAS_string( 0.20, 0.82, lumi_string, 0.04)

    if "normalised" in name:
        text_box = "normalised cross-section"
    else:
        text_box = "absolute cross-section"
    #make_ATLAS_string( 0.60, 0.87, text_box, 0.035)
    al.make_ATLAS_string( 0.60, 0.9, text_box, 0.035)    
        
    c1.cd()
    if "normalised" in variable:
        name = name + "_" + truth_level + "_normalised.pdf"
    else:
        name = name + "_" + truth_level + ".pdf"
        
    c1.Print(name)       


def get_response(obs, hist_type, dsid, syst, path, debug):

    """ write some info Jay """

    from ROOT import TFile, gROOT, TH1D, RooUnfoldResponse

    variable = obs.name
    
    if ((hist_type == "reco_particle") or (hist_type == "reco_parton")):
        input_file = TFile(path + "/" + dsid + "/" + syst + "_unfolding_input.root", "READ")
        gROOT.cd()
        truth_type = "particle"
        if "parton" in hist_type:
            truth_type = "parton"

        if not obs.double_differential:
            migration = input_file.Get("m_em_" + hist_type + "_" + variable + "_" + syst).Clone(id_generator())
            reco = migration.ProjectionX().Clone(id_generator())
            truth = get_histogram(obs, truth_type, dsid, syst, path, debug)
            response_new = RooUnfoldResponse(reco, truth, migration)
            response_new.UseOverflow(True)
            input_file.Close()
            return [response_new, migration]
        else:
            migrations = []
            dimension = len(obs.secondary_reco_projections)
            for mig_x in range(1, dimension + 1):
                for mig_y in range(1, dimension + 1):
                    name = "m_em_" + hist_type + "_" + variable + "_" + str(mig_y) + "_" + str(mig_x)+ "_" + syst
                    migrations.append(input_file.Get(name).Clone(name + "_" + id_generator()))
            migration = combine_migration(migrations, dimension)

            reco = migration.ProjectionX().Clone(id_generator())
            truth = get_histogram(obs, truth_type, dsid, syst, path, debug)
            response_new = RooUnfoldResponse(reco, truth, migration)
            response_new.UseOverflow(True)
            input_file.Close()
            return [response_new, migration]


    elif (("reco_particle_pseudo" in hist_type) or ("reco_parton_pseudo" in hist_type)):
        input_file = TFile(path + "/" + dsid + "_unfolding_input.root", "READ")
        gROOT.cd()
        number = hist_type[hist_type.find(":") + 1 : ]
        new_hist_type = "reco_particle"
        if "parton" in hist_type:
            new_hist_type = "reco_parton"
            
        if not obs.double_differential:

            migration = input_file.Get("m_em_" + new_hist_type + "_" + variable + "_pseudo_" + number + "_even").Clone(id_generator())
            reco = get_histogram(obs, hist_type.replace("_particle","").replace("_parton","").replace("odd","even"), dsid, "nominal", path, False)            
            if "odd" in hist_type:
                migration = input_file.Get("m_em_" + new_hist_type + "_" + variable + "_pseudo_" + number + "_odd").Clone(id_generator())
                reco = get_histogram(obs, hist_type.replace("_particle","").replace("_parton","").replace("even","odd"), dsid, "nominal", path, False)

            truth_type = "particle"
            if "parton" in hist_type:
                truth_type = "parton"
            temp_hist_type = hist_type.replace("reco_","")
            truth = get_histogram(obs, temp_hist_type, dsid, "nominal", path, False)

            response_new = RooUnfoldResponse(reco, truth, migration)
            response_new.UseOverflow(True)
            input_file.Close()
            return [response_new, migration]

        else:

            migrations = [] ###-- List of all the individual migrations --###

            dimension = len(obs.secondary_reco_projections)
            for i in range(0, dimension):
                for j in range(0, dimension):
                    if "even" in hist_type:
                        migrations.append(input_file.Get("m_em_"+new_hist_type+"_"+variable+"_"+str(j+1) + "_" + str(i+1) + "_pseudo_" + number + "_even").Clone(id_generator()))
                    elif "odd" in hist_type:
                        migrations.append(input_file.Get("m_em_"+new_hist_type+"_"+variable+"_"+str(j+1) + "_" + str(i+1) + "_pseudo_" + number + "_odd").Clone(id_generator()))

            migration = combine_migration(migrations, dimension)
            return [0, migration]
        #    dimensions = len(obs.secondary_projections)
        #    histograms = []
        #    for i in range(0, dimensions):
        #        hist = input_file.Get("h_em_" + new_hist_type + "_" + variable + "_pseudo_" + number + "_" + str(i)).Clone(id_generator())
        #        histograms.append(hist)
        #    input_file.Close()
        #    hist = combine_histograms(histograms)
        #    return hist
        

    else:
        print "get_histogram: Unknown histogram type",hist_type

def normalise_by_row(response_hist, truth_hist = False, reco_hist = False, include_acceptance = True):
    
    """ Function to Normalise a histogram by the Row 
        including acceptance effects if a histogram 
        is provided """

    if not truth_hist:
        truth_hist = response_hist.ProjectionY()
    if not reco_hist:
        reco_hist = response_hist.ProjectionX()        
        
    acceptance = []

    for i in range(1, reco_hist.GetNbinsX()+1):
        if include_acceptance:
            if not truth_hist.GetBinContent(i) == 0:
                acceptance.append(response_hist.ProjectionY().GetBinContent(i)/truth_hist.GetBinContent(i))
            else:
                acceptance.append(0.)
        else:
            acceptance.append(1.)

    sum_of_rows = [] # Where sum_of_rows[0] is the sum of the first row.
    for row in range(1, reco_hist.GetNbinsX()+1):
        sum_of_colum_entries_for_row = 0.
        for column in range(1, reco_hist.GetNbinsX()+1):
            sum_of_colum_entries_for_row = sum_of_colum_entries_for_row + response_hist.GetBinContent(column, row)
        sum_of_rows.append(sum_of_colum_entries_for_row)

    for row in range(1, reco_hist.GetNbinsX()+1):
        for column in range(1, reco_hist.GetNbinsX()+1):
            bin_content = 0
            if not sum_of_rows[row-1] == 0 and not acceptance[column-1] == 0:
                bin_content = round((response_hist.GetBinContent(column, row)/sum_of_rows[row-1]),4) * acceptance[column-1]
            response_hist.SetBinContent(column, row, bin_content)

    return response_hist

def get_sample_type(sample):

    """ Return Sample Type """

    if "fake" in sample[4] or "W" in sample[4]:
        return "fakes"
    elif "ttbar:PowhegPythia6_nonAllHadronic" in sample[4]:
        return "ttbar:PowhegPythia6_nonAllHadronic"
    elif "ttbar:PowhegPythia8_dilepton" in sample[4]:
        return "ttbar:PowhegPythia8_dilepton"
    elif "ttbar:Sherpa_dilepton_af2" in sample[4]:
        return "ttbar:Sherpa_dilepton_af2"   
    elif "ttbar:aMC@NLOPythia8_dilepton_af2" in sample[4]:
        return "ttbar:aMC@NLOPythia8_dilepton_af2"
    elif "ttbar:PowhegHerwig7_dilepton_af2" in sample[4]:
        return "ttbar:PowhegHerwig7_dilepton_af2"
 
    elif "single_top" in sample[4] or "Wt" in sample[4]:
        return "single_top"
    elif "ztautau" in sample[4] or "zee" in sample[4] or "zmumu" in sample[4]:
        return "drell-yan"
    elif "ttV" in sample[4]:
        return "ttV"
    elif "diboson" in sample[4]:
        return "diboson"
    elif "data" in sample[4]:
        return "data"

def get_run_number(name):

    """ Function to get run number from DESY-formatted file name """

    string = str(name)

    if "data.root" in string:
        return "data"
    else:
        index1 = string.find(".root")
        run_number = string[index1-6:index1]

        if "a.root" in name:
            run_number =  string[index1-7:index1]

        return run_number

def is_up_systematic(systematic):

    """ Function to take a systematic name and decide if it is an UP variation """

    if "JER" in systematic:
        return False
    
    if "UP" in systematic or "1up" in systematic or "_up_" in systematic or "Up" in systematic or "_up" in systematic:
        return True
    else:
        return False

def is_down_systematic(systematic):

    """ Function to take a systematic name and decide if it is a DOWN variation """

    if "JER" in systematic:
        return False
        
    if "DOWN" in systematic or "1down" in systematic or "_down_" in systematic or "Down" in systematic or "_down" in systematic:
        return True
    else:
        return False

def is_symmetric_systematic(systematic):

    """ Function to take a systematic name and decide if it is a symmetric variation """

    if "MET_SoftTrk_ResoPara" in systematic or "MET_SoftTrk_ResoPerp" in systematic or "JER" in systematic:
        return True
    else:
        return False
    
def get_histogram_from_file(sample, observable, systematic, is_fake = False):

    """ Get a histogram from a sample and file """

    from ROOT import TFile, SetOwnership, gROOT
    
    path_to_file = "./UnfoldingInput/" + sample + "/" + systematic + "_unfolding_input.root"
    if "fake" in sample:
        path_to_file = "./UnfoldingInput/" + sample.replace("fake","") + "/" + systematic + "_fake_unfolding_input.root"
    input_file = TFile(path_to_file, "READ")
    gROOT.cd()
    
    hist = input_file.Get("h_em_reco_" + observable + "_" + systematic)
    hist.SetDirectory(gROOT)  ###-- ROOT is sooo stupid! --###
    SetOwnership(hist, 0)

    return hist




def get_bin_label(obs, axis, bin_x):

    """ Function to create an axis label in the form 'low edge / up edge'

    name: any input string that has a standard variable name (e.g. ttbar_pt)
    axis: pointer to TAxis object
    bin_: bin index

    """

    new_label = "Not Found"
    if obs.name == "ph_pt": ### We don't usually want the trailing .0 for integer bin labels ###
      new_label =  "#splitline{" + str(int(axis.GetBinLowEdge(bin_x))) + "#minus}{" + str(int(axis.GetBinUpEdge(bin_x))) + "}"
 #   else:
#    elif matrix.GetXaxis().GetBinLowEdge(bin_x) % 10 == 0 and not matrix.GetXaxis().GetBinLowEdge(bin_x) % 10 == 0:
     # new_label =  "#splitline{" + str(int(matrix.GetXaxis().GetBinLowEdge(bin_x))) + "#minus}{" + str(int(matrix.GetXaxis().GetBinUpEdge(bin_x))) + "}"
    else:
     # print bin_x, axis.GetBinLowEdge(bin_x), round(axis.GetBinLowEdge(bin_x),2)
      new_label = "#splitline{" + str(round(axis.GetBinLowEdge(bin_x),2)) + "#minus}{" + str(round(axis.GetBinUpEdge(bin_x),2)) + "}"

  #         new_label = "#splitline{" + str(axis.GetBinLowEdge(bin_x)) + "#minus}{" + str(axis.GetBinUpEdge(bin_x)) + "}"
    
    return new_label

def normalise_by_row(response_hist, truth_hist = False, reco_hist = False, include_acceptance = True):
    
    """ 
    Function to Normalise a histogram by the Row, including acceptance effects if a histogram is provided 
    """

    from ROOT import TH1D, TH2D

    new_response_hist = response_hist.Clone(id_generator())

    ###-- If a truth hist and reco hist aren't provided, assume we're not including acceptance effects --###
    if not truth_hist:
        truth_hist = response_hist.ProjectionY()
    if not reco_hist:
        reco_hist = response_hist.ProjectionX()        
        
    acceptance = []

    for i in range(1, reco_hist.GetNbinsX()+1):
        if include_acceptance:
            if not truth_hist.GetBinContent(i) == 0:
                acceptance.append(response_hist.ProjectionY().GetBinContent(i)/truth_hist.GetBinContent(i))
            else:
                acceptance.append(0.)
        else:
            acceptance.append(1.)

    sum_of_rows = [] # Where sum_of_rows[0] is the sum of the first row.
    for row in range(1, reco_hist.GetNbinsX()+1):
        sum_of_colum_entries_for_row = 0.
        for column in range(1, reco_hist.GetNbinsX()+1):
            sum_of_colum_entries_for_row = sum_of_colum_entries_for_row + response_hist.GetBinContent(column, row)
        sum_of_rows.append(sum_of_colum_entries_for_row)

    for row in range(1, reco_hist.GetNbinsX()+1):
        for column in range(1, reco_hist.GetNbinsX()+1):
            bin_content = 0
            if not sum_of_rows[row-1] == 0 and not acceptance[column-1] == 0:
                bin_content = round((response_hist.GetBinContent(column, row)/sum_of_rows[row-1]),4) * acceptance[column-1]
            new_response_hist.SetBinContent(column, row, bin_content)

    return new_response_hist
    
def draw_migration_matrix(obs, matrix, name, maximum=1.0):

    """ Function to draw a migration matrix 

    matrix : any 2D histogram
    name: output string for pdf/eps file
    maximum: Maximum z-axis value (shouldn't be more than 1)
    double_line_point: if it's a double differential response matrix, draw lines every n bins

    """

    import atlas_labels as al
    from ROOT import TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership
    import math

    ###-- Configure the style to account for the z-axis labels --###
    gROOT.SetBatch(True)
    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.15)
    AtlasStyle.SetPadBottomMargin( 0.20)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()
 #   al.set_palette("green",99)
    al.set_palette(1,0) 
    c1 = TCanvas()
    normalise_by_row(matrix, matrix.ProjectionY(), matrix.ProjectionX(), False)
    new_matrix = TH2D()
    new_matrix = TH2D(matrix.GetName() + "_new", ";" + matrix.GetXaxis().GetTitle() + ";" + matrix.GetYaxis().GetTitle(),\
                      matrix.GetNbinsX(), 0., matrix.GetNbinsX(),\
                      matrix.GetNbinsY(), 0., matrix.GetNbinsY())

    for bin_x in range(1, matrix.GetNbinsX()+1):
        if matrix.GetNbinsX() < 13:
            new_matrix.GetXaxis().SetBinLabel(bin_x, get_bin_label(name, matrix.GetXaxis(), bin_x))
        else:
            new_matrix.GetXaxis().SetBinLabel(bin_x, "")
        for bin_y in range(1, matrix.GetNbinsY()+1):
            new_matrix.SetBinContent(bin_x, bin_y, matrix.GetBinContent(bin_x, bin_y))
            if matrix.GetNbinsY() < 13:
                new_matrix.GetYaxis().SetBinLabel(bin_y, get_bin_label(name, matrix.GetYaxis(), bin_y))
            else:
                new_matrix.GetYaxis().SetBinLabel(bin_y, "")

    new_matrix.GetXaxis().SetTitle(obs.reco_axis_name)
    new_matrix.GetYaxis().SetTitle(obs.particle_axis_name)   
    if "parton" in name:
        new_matrix.GetYaxis().SetTitle(obs.parton_axis_name)
    new_matrix.SetMaximum(maximum)
    new_matrix.SetMinimum(0.0)
    if matrix.GetNbinsX() < 13 and matrix.GetNbinsY() < 13:
        new_matrix.Draw("COLZ TEXT")
    else:
        new_matrix.Draw("COLZ")


    if obs.double_differential:
        nbins = new_matrix.GetNbinsX()        
        line_points = obs.get_boundary_points()
        for line in line_points:
            if line == line_points[len(line_points)-1]:
                continue ###--- Skup the last one since it overdraws the axes --###
            line_x = TLine(0., line, nbins, line)
            line_x.SetLineColor(kGray)
            line_x.SetLineWidth(2)
            line_x.SetLineStyle(2)
            SetOwnership(line_x, 0)
            line_x.Draw("SAME")

            line_y = TLine(line, 0.,line,nbins)
            line_y.SetLineColor(kGray)
            line_y.SetLineWidth(2)
            line_y.SetLineStyle(2)
            SetOwnership(line_y, 0)
            line_y.Draw("SAME")            


    if obs.double_differential: ###-- Add some extra labels if it's double differential --###
        c1.SetLeftMargin(0.2)
        new_matrix.GetXaxis().SetLabelOffset(0.009)
        label_counter = 0
        print obs.secondary_labels
        bin_index = 0
        y_bins = []
        for bins in obs.bins:
            print "Bin to use",int(math.floor(len(bins)/2))+bin_index
            new_matrix.GetXaxis().SetBinLabel(int(math.floor(len(bins)/2)) + bin_index, obs.secondary_labels[label_counter])
            bin_index = bin_index + len(bins) - 1
            label_counter = label_counter + 1
            new_bins = bins.tolist()
            for x in new_bins[:len(new_bins)-1]:
                y_bins.append(str(round(x,2)))
        print y_bins
        for y_bin in range(1,new_matrix.GetNbinsY()+1):
            new_matrix.GetYaxis().SetBinLabel(y_bin, y_bins[y_bin-1])
   

    #al.make_ATLAS_label(  0.13, 0.96,  1, c1, 0.04, al.ATLAS_PRELIM_SIM)
  #  al.make_ATLAS_label(  0.13, 0.96,  1, c1, 0.04, "  Simulation Preliminary")        
  #  al.make_ATLAS_string( 0.60, 0.96, al.LUMI_STRING, 0.04)    
    
    c1.Print(name)

def get_systematic_type(systematic_name):

    """ Function to identify what type of systematic a name corresponds to """

    type_string = "NONE"

    if "nominal" in systematic_name:
        return "NOMINAL"
    if "JES" in systematic_name or "JER" in systematic_name or "JVT" in systematic_name:
        return "JES"
    if "shower" in systematic_name:
        return "SHOWER"
    if "nlo" in systematic_name:
        return "NLO"
    if "rad" in systematic_name:
        return "RADIATION"
    if "pileup" in systematic_name:
        return "PILEUP"
    if "luminosity" in systematic_name:
        return "LUMI"
    if "PDF" in systematic_name:
        return "PDF"
    if "xsec" in systematic_name or "shape" in systematic_name:
        return "BACKGROUND"
    if "MET" in systematic_name:
        return "MET"
    if "BTag" in systematic_name:
        return "BTAG"
    if "EG" in systematic_name or "_EL_" in systematic_name or "MUON" in systematic_name or "_MU_" in systematic_name:
        return "LEPTON"

    return type_string

def generate_result_json(variable, sample, result, file_path = "./"):

    """ 
    Function to store the cross-section numbers from either unfolded data or truth MC 

    """

    ###--- Construct output JSON file --###
    data = {"VARIABLE"   : variable,
            "LATEX"      : get_latex_name(variable),
            "NBINS"      : result.GetNbinsX(),
            }

    for bin_x in range(0, result.GetNbinsX()):
        data.update({"BIN_" + str(bin_x) : result.GetBinContent(bin_x+1)})

    hist_name = variable + "_" + sample

    if normalise:
	hist_name = "normalised_"+ variable + "_" + sample

    if use_prefit:
	hist_name = hist_name + "_prefit"

    with open(file_path + hist_name +"_" +channel+".json", 'w') as f :
	if not config.QUIET:
	    print "FILE OPEN",f
        string = json.dumps(data, ensure_ascii=False)
        f.write(string)

    return

#def generate_json(variable, syst_name, nominal, systematic_up, systematic_down, file_path = "./"):
#
#    """ Function to generate JSON file """
#
#    ###--- Determine what type of systematic this is --###
#    syst_type = get_systematic_type(syst_name)
#
#    ###--- Construct output JSON file --###
#    data = {"VARIABLE"   : variable,
#            "LATEX"      : get_latex_name(variable),
#            "SYSTEMATIC" : syst_name.replace("_up", "").replace("_UP",""),
#            "TYPE"       : syst_type,
#            "NBINS"      : nominal.GetNbinsX(),
#            }
#
#    ###--- +/- sign in systematic indicates if it should be \pm or \mp in tables ---###
#    for bin_x in range(0, nominal.GetNbinsX()):
#        syst_up      = systematic_up.GetBinContent(bin_x+1)  
#        syst_down    = systematic_down.GetBinContent(bin_x+1)
#        if syst_type == "NOMINAL":
#            syst_up   = systematic_up.GetBinError(bin_x+1)
#            syst_down = systematic_up.GetBinError(bin_x+1)
#        
#        largest_syst = syst_up
#        syst_sym     = 0
#        if abs(syst_down) > abs(syst_up):
#            largest_syst = syst_down
#
#        if syst_up > 0 and syst_down < 0:
#            syst_sym = abs(largest_syst)
#        elif syst_up < 0 and syst_down > 0:
#            syst_sym = -1 * abs(largest_syst)
#        elif syst_up == syst_down: ###-- e.g. JER --###
#            if syst_up > 0:
#                syst_sym = abs(largest_syst)
#            else:
#                syst_sym = -1 * abs(largest_syst)
#        else: ### Probably a fucked-up systematic ###
#            syst_sym = largest_syst
#
#        data.update({"BIN_" + str(bin_x) + "_UP"   : syst_up})
#        data.update({"BIN_" + str(bin_x) + "_DOWN" : syst_up})
#        data.update({"BIN_" + str(bin_x) + "_SYMM" : syst_sym})
#
#        rel_syst_up    = 0.
#        rel_syst_down  = 0.
#        rel_syst_sym   = 0.
#
#        if not nominal.GetBinContent(bin_x) == 0:
#            rel_syst_up   = syst_up   / nominal.GetBinContent(bin_x+1)
#            rel_syst_down = syst_down / nominal.GetBinContent(bin_x+1)
#            rel_syst_sym  = syst_sym  / nominal.GetBinContent(bin_x+1)
#        
#        data.update({"BIN_" + str(bin_x) + "_REL_UP"   : rel_syst_up})
#        data.update({"BIN_" + str(bin_x) + "_REL_DOWN" : rel_syst_up})
#        data.update({"BIN_" + str(bin_x) + "_REL_SYMM" : rel_syst_sym})        
#
#    hist_name = variable + "_" + syst_name.replace("_up", "").replace("_UP","").replace("_1up","").replace("_Up","")
#    if normalise:
#	hist_name = "normalised_"+variable + "_" + syst_name.replace("_up", "").replace("_UP","").replace("_1up","").replace("_Up","")
#    if use_prefit:
#        hist_name = hist_name + "_prefit"
#
#    with open(file_path + hist_name + "_"+channel+".json", 'w') as f :
#        print "FILE OPEN",f
#        string = json.dumps(data, ensure_ascii=False)
#        f.write(string)


def poisson_fluctuate(hist):

    """
    Return a copy of a histogram with Poisson fluctuated bin entries 
    NOTE: Doesn't recalculate errors!
    """

    from ROOT import TH1D
    
    new_hist = hist.Clone(str(id_generator()))
    for i in range(0, hist.GetNbinsX()):
        old_bin_error = 0
        if not hist.GetBinContent(i) == 0:
            new_hist.SetBinContent(i, poisson_fluctuate(hist.GetBinContent(i)))
    return new_hist


def divide_by_bin_width(histogram, factor = 1.):

    """ Function to divide the entries in a histogram by bin width """

    from ROOT import TH1
    TH1.SetDefaultSumw2()
    
    nbins = histogram.GetNbinsX()
    bin_counter = 1

    while bin_counter <= nbins:
        x_low = histogram.GetXaxis().GetBinLowEdge(bin_counter)
        x_high = histogram.GetXaxis().GetBinUpEdge(bin_counter)
        bin_width = abs(x_high - x_low)/factor
        if not (bin_width == 0):
            bin_content = histogram.GetBinContent(bin_counter)/bin_width
            if not histogram.GetBinContent(bin_counter) == 0:                
                bin_error = histogram.GetBinError(bin_counter)/histogram.GetBinContent(bin_counter)
            else:
                bin_error = 0.0
            histogram.SetBinContent(bin_counter, bin_content)
            histogram.SetBinError(bin_counter, bin_error*bin_content)
        bin_counter = bin_counter + 1
    
    return histogram




    
###################################################################
###  Code to get unfolding response matrices, efficiencies etc. ###
###  There's a good chance you'll need to configure this        ###
###################################################################
    

def get_efficiency(obs, dsid, hist_type, syst, path, channel = "em", debug = False):

    """ 
    Return the efficiency curve, defined as:
    events_passing_reco_and_fid / events_passing_reco
    
    obs: standard observable class
    channel: specify a channel
    syst: centrally defined systematic name
    sample: sample MC number (e.g. 410000)
    path: path to input files
    """

    from ROOT import gROOT, TFile, TH1D, TH2D
    import unfold_config as config

    input_file = TFile(path + str(dsid) + "/" + syst + "_unfolding_input.root", "READ")
    gROOT.cd()

    syst_to_use = syst
    variable = obs.name

    ###-- Need to find a better way of dealing with systematics --###
    if syst == "lumi_UP" or syst == "lumi_DOWN" \
      or "xsec" in syst \
      or "parton" in syst \
      or "shape" in syst \
      or "af2" in syst \
      or "shower" in syst \
      or ("nlo" in syst and not ("PDF" in syst or "CT14" in syst or "MMHT" in syst)) or "rad" in syst:
        syst_to_use = "nominal"

    if debug:
        print "GetEfficiency:"
        print "    Input File = " + path + str(dsid)+"_unfolding_input.root",input_file
        print "    Migration  = m_" + channel + "_reco_particle_" + variable + "_" + syst_to_use
        print "    Reco       = h_" + channel + "_reco_"          + variable + "_" + syst_to_use

    migration = get_response( obs=obs, hist_type="reco_"+hist_type, dsid=dsid, syst=syst, path=path, debug=debug)[1].Clone(id_generator())
    reco      = get_histogram(obs=obs, hist_type="reco",            dsid=dsid, syst=syst, path=path, debug=debug).Clone(id_generator())

    if syst == "lumi_UP":
        reco.Scale(config.LUMI_UP_SCALE)
        migration.Scale(config.LUMI_UP_SCALE)        
    if syst == "lumi_DOWN":
        reco.Scale(config.LUMI_DOWN_SCALE)
        migration.Scale(config.LUMI_DOWN_SCALE)                

    return_hist = migration.ProjectionX()
    return_hist.Divide(reco)    

    if debug:
        print "    Returning efficiency hist with integral = ",return_hist.Integral()
    return return_hist
    
def get_response_from_histograms(obs, channel, sample, syst, path, is_particle = True, debug = False):

    """ 
    Function to construct the response matrix from histograms 
    
    variable: standard varible name
    channel: channel name
    sample: MC sample id (e.g. 410000)
    path: path to unfolding input files
    """

    from ROOT import TH1D, TH2D, TFile, RooUnfoldResponse, gROOT
    import unfold_config as config
    
    if debug:
        print "get_response_from_histograms: "

    variable = obs.name
    input_file = TFile(path + str(sample) + "/" + syst + "_unfolding_input.root", "READ")

    gROOT.cd()

    syst_to_use = syst
    if syst == "lumi_UP" or syst == "lumi_DOWN" or syst == "parton":
        syst_to_use = "nominal" ###-- Use nominal response matrix --###

    truth_level = "particle_"
    if not is_particle:
        truth_level = "parton_"
    

    migration     = input_file.Get("m_" + channel + "_reco_" + truth_level + variable + "_" + syst_to_use).Clone(id_generator())
    truth         = input_file.Get("h_" + channel + "_" + truth_level      + variable + "_" + syst_to_use).Clone(id_generator())
    reco          = input_file.Get("h_" + channel + "_reco_"               + variable + "_" + syst_to_use).Clone(id_generator())

    #### Correction in case central lumi changed ####
    
    if syst == "lumi_UP":
        reco.Scale(config.LUMI_SCALE_UP)
        migration.Scale(config.LUMI_SCALE_UP)
    if syst == "lumi_DOWN":
        reco.Scale(config.LUMI_SCALE_DOWN)
        migration.Scale(config.LUMI_SCALE_DOWN)
    
    if debug:
        print "    reco_integral = ",reco.Integral()
        print "    particle in t = ",truth.Integral()
        print "    migration int = ",migration.Integral()
        
    response_new = RooUnfoldResponse(reco, truth, migration)
    response_new.UseOverflow(True)

    input_file.Close()
    return [response_new, migration]
    
def get_background(obs, syst, path, channel = "em", debug = False, scale = ""):

    """ 
    Wrap all the background mess into one function .
    """

    from ROOT import gROOT, TFile, TH1D, TH2D
    import unfold_config as config
    
    ###-- Get the nominal histogram as a template (ignores content) --###
    variable = obs.name    
    input_file = TFile(path + "410503/nominal_unfolding_input.root", "READ")
    gROOT.cd()

    hist = get_histogram(obs=obs, hist_type="reco", dsid="410503", syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background")

    input_file.Close()
    hist.Reset()

    ###-- Fake background from MC --###
    background_numbers_fake = [
        "410501", ###-- ttbar --###
        "410011","410012", #t-channel
        "364170","364171","364172","364173","364174","364175","364176","364177","364178","364179", ###-- W+jets --###
        "364180","364181","364182","364183","364156","364157","364158","364159","364160","364161",
        "364162","364163","364164","364165","364166","364167","364168","364169","364184","364185",
        "364186","364187","364188","364189","364190","364191","364192","364193","364194","364195",
        "364196","364197",
        ]

    ###-- Single top (Wt only since right now we only consider emu --###
    background_numbers_st = [
        "410016","410015",
        ]
    if scale == "Wt_xsec_shape":  ###-- These are the diagram removal samples --###
        background_numbers_st = [
            "410064","410065",
            ]        

    ###-- Z->tautau backgrounds. Split by Zpt and invariant mass --####
    background_numbers_ztau = [
        "364128","364129","364130","364131","364132","364133","364134","364135","364136","364137",                      
        "364138","364139","364140","364141","364210","364211",#"364212",
        "364213","364214","364215",
        ]

    ###-- Diboson backgrounds (only those applicable to emu) --###
    background_numbers_db = [
        "363355","363356","363357","363358","363359","363360",
        "363489","363490","363491","363492","363493","363494",
        #"361063","361064","361065","361066","361067","361068","361070","361071","361072",
        #"361073","361077","361091","361092","361093","361094","361095","361096","361097",
        ]

    ###-- Same-flavour Z decays (not included since emu final state) --###
    background_numbers_dy = [
    ]

    background_numbers_ttV = [    ##added by MFW##
        "410155","410156","410157","410218","410219","410220",
        "410215", #tWZ 
        "410080", #tttt
        "410081", #ttWW
        "410049", #tZ
        "410050", #tZ
    ]

    ###-- Append all the singal background samples to fakes as they contribute a small amount --###
    background_numbers_fake = background_numbers_fake + background_numbers_st + background_numbers_ztau + background_numbers_dy + background_numbers_db + background_numbers_ttV

    ###-- Construct the total histograms --###
    h_st   = hist.Clone("h_st_"   + id_generator())
    h_dy   = hist.Clone("h_dy_"   + id_generator())
    h_ztau = hist.Clone("h_ztau_" + id_generator())
    h_fake = hist.Clone("h_fake_" + id_generator())
    h_db   = hist.Clone("h_db_"   + id_generator())
    h_ttV  = hist.Clone("h_ttV_"  + id_generator())

    for i in background_numbers_st:
        try:
            input_file = TFile(path + str(i) + "/" +syst + "_unfolding_input.root", "READ")            
            gROOT.cd()
            temp_hist = get_histogram(obs=obs, hist_type="reco", dsid=i, syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background" + i)
            h_st.Add(temp_hist)
            input_file.Close()
        except:
            print "Couldn't read background file",path + str(i) + "/" +syst + "_unfolding_input.root"

    for i in background_numbers_db:
        try:
            input_file = TFile(path + str(i) + "/" +syst + "_unfolding_input.root", "READ")
            gROOT.cd()
            temp_hist = get_histogram(obs=obs, hist_type="reco", dsid=i, syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background" + i)
            h_db.Add(temp_hist)
            input_file.Close()
        except:
            "Couldn't read background file",i

    for i in background_numbers_ztau:
        try:
            input_file = TFile(path + str(i) + "/" +syst + "_unfolding_input.root", "READ")            
            gROOT.cd()
            temp_hist = get_histogram(obs=obs, hist_type="reco", dsid=i, syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background" + i)
            h_ztau.Add(temp_hist)
            input_file.Close()
        except:
            "Couldn't read background file",path + "/" + i + "/" +syst + "_unfolding_input.root"

    for i in background_numbers_fake:
        try:
            #MFW had to hack this to make it read in fake files - needs to be revisited
            #input_file = TFile(path + str(i) + "/" +syst + "_fake_unfolding_input.root", "READ")            
            gROOT.cd()
            temp_hist = get_histogram(obs=obs, hist_type="reco", dsid=i+"_fake", syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background" + i)
            h_fake.Add(temp_hist)
            #input_file.Close()     
        except:
            "Couldn't read background file",path + "/" + i + "/" +syst + "_unfolding_input.root"

    for i in background_numbers_dy:
        try:
            input_file = TFile(path + str(i) + "/" + syst + "_unfolding_input.root", "READ")            
            gROOT.cd()
            temp_hist = get_histogram(obs=obs, hist_type="reco", dsid=i, syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background" + i)
            h_dy.Add(temp_hist)
            input_file.Close()     
        except:
            "Couldn't read background file",path + "/" + i + "/" +syst + "_unfolding_input.root"

    for i in background_numbers_ttV:
        try:
            input_file = TFile(path + str(i) + "/" + syst + "_unfolding_input.root", "READ")            
            gROOT.cd()
            temp_hist = get_histogram(obs=obs, hist_type="reco", dsid=i, syst=syst, path=path).Clone("h_"+channel+"_reco_"+variable+"_"+syst+"_background" + i)
            h_ttV.Add(temp_hist)
            input_file.Close()     
        except:
            "Couldn't read background file",path + "/" + i + "/" +syst + "_unfolding_input.root"


    ###-- Scale the Fakes --###
    h_fake.Scale(config.FAKE_SCALE)
    
    if not scale == "":
        if scale == "Wt_xsec_UP":
            h_st.Scale(config.ST_WT_SCALE_UP)
        elif syst == "Wt_xsec_DOWN":
            h_st.Scale(config.ST_WT_SCALE_DOWN)
            
        elif scale == "db_xsec_UP":
            h_db.Scale(config.DIBOSON_SCALE_UP)
        elif scale == "db_xsec_DOWN":
            h_db.Scale(config.DIBOSON_SCALE_DOWN)
            
        elif scale == "Ztau_xsec_UP":
            h_ztau.Scale(config.ZTAUTAU_SCALE_UP)                        
        elif scale == "Ztau_xsec_DOWN":
            h_ztau.Scale(config.ZTAUTAU_SCALE_DOWN)            
            
        elif scale == "fake_xsec_UP":
            h_fake.Scale(config.FAKE_SCALE_UP)            
        elif scale == "fake_xsec_DOWN":
            h_fake.Scale(config.FAKE_SCALE_DOWN)

    #print "ST",h_st.Integral()
    #print "DB",h_db.Integral()
    #print "FK",h_fake.Integral()
    #print "ZT",h_ztau.Integral()
    #raw_input("WAIT")
    ###-- Just add everything to single top and return that --###

    print "St:", h_st.Integral(), "Dy:", h_dy.Integral(), "Db:", h_db.Integral(), "Fake:", h_fake.Integral(), "ztau:", h_ztau.Integral(), "ttV:", h_ttV.Integral()
    h_st.Add(h_dy)
    h_st.Add(h_db)    
    h_st.Add(h_fake) #MFW
    h_st.Add(h_ztau)
    h_st.Add(h_ttV)

    if scale == "lumi_UP":
        h_st.Scale(config.LUMI_SCALE_UP)
    if scale == "lumi_DOWN":
        h_st.Scale(config.LUMI_SCALE_DOWN)

    return h_st
    
    
def get_data_histogram(obs, channel, path, debug = False):

    """ Simple get function for the data histogram """

    from ROOT import TFile, TH1D, TH2D, gROOT
    
    input_file = TFile(path + "data_unfolding_input.root", "READ")
    gROOT.cd()
    variable = obs.name
    hist = input_file.Get("h_" + channel + "_reco_" + variable + "_nominal").Clone("h_" + channel + "_particle_" + variable + "_data")
    input_file.Close()

    return hist
    
    
def get_ttbar_histogram(obs, channel, run_number, syst, path, debug = False):

    """ Simple get function for ttbar histogram """

    from ROOT import TFile, TH1D, TH2D, gROOT

    input_file = TFile(path + run_number + "_unfolding_input.root", "READ")
    gROOT.cd()
    variable = obs.name
    hist = input_file.Get("h_" + channel + "_reco_" + variable + "_" + syst).Clone("h_" + channel + "_reco_" + variable + "_" + syst +  "_ttbar")
    input_file.Close()

    return hist

def get_ttbar_non_fiducial_histogram(obs, channel, run_number, syst, path):

    """ Simple get function for ttbar histogram where events pass reco but not truth """

    from ROOT import TFile, TH1D, TH2D, gROOT
    
    input_file = TFile(path + run_number + "_unfolding_input.root", "READ")
    gROOT.cd()
    variable = obs.name
    hist = input_file.Get("h_" + channel + "_reco_no_truth_" + variable + "_" + syst).Clone("h_" + channel + "_reco_" + variable + "_" + syst +  "_ttbar")
    
    input_file.Close()

    return hist



# This class implements the pdg rounding rules indicated in
# section 5.3 of doi:10.1088/0954-3899/33/1/001
#
# Note: because it uses round (and in general floats), it is affected
# by the limitations described in
# http://docs.python.org/library/functions.html#round
#  and
# http://dx.doi.org/10.1145/103162.103163
#
# davide.gerbaudo@gmail.com
# September 2012

def pdgRound(value, error) :
    "Given a value and an error, round and format them according to the PDG rules for significant digits"
    def threeDigits(value) :
        "extract the three most significant digits and return them as an int"
        return int(("%.2e"%float(error)).split('e')[0].replace('.','').replace('+','').replace('-',''))
    def nSignificantDigits(threeDigits) :
        assert threeDigits<1000,"three digits (%d) cannot be larger than 10^3"%threeDigits
        if threeDigits<101 : return 2 # not sure
        elif threeDigits<355 : return 2
        elif threeDigits<950 : return 1
        else : return 2
    def frexp10(value) :
        "convert to mantissa+exp representation (same as frex, but in base 10)"
        valueStr = ("%e"%float(value)).split('e')
        return float(valueStr[0]), int(valueStr[1])
    def nDigitsValue(expVal, expErr, nDigitsErr) :
        "compute the number of digits we want for the value, assuming we keep nDigitsErr for the error"
        return expVal-expErr+nDigitsErr
    def formatValue(value, exponent, nDigits, extraRound=0) :
        "Format the value; extraRound is meant for the special case of threeDigits>950"
        roundAt = nDigits-1-exponent - extraRound
        nDec = roundAt if exponent<nDigits else 0
        nDec = max([nDec, 0])
        return ('%.'+str(nDec)+'f')%round(value,roundAt)
    tD = threeDigits(error)
    nD = nSignificantDigits(tD)
    expVal, expErr = frexp10(value)[1], frexp10(error)[1]
    extraRound = 1 if tD>=950 else 0
    return (formatValue(value, expVal, nDigitsValue(expVal, expErr, nD), extraRound), 
            formatValue(error,expErr, nD, extraRound))

def test(valueError=(0., 0.)) :
    val, err = valueError
    print val,' +/- ',err,' --> ',
    val, err = pdgRound(val, err)
    print ' ',val,' +/- ',err







def generate_result_json(variable, sample, result, file_path = "./"):

    """ Function to store the cross-section numbers from either unfolded data or truth MC """

    ###--- Construct output JSON file --###
    data = {"VARIABLE"   : variable,
     #       "LATEX"      : get_latex_name(variable),
            "NBINS"      : result.GetNbinsX(),
            }

    for bin_x in range(0, result.GetNbinsX()):
        data.update({"BIN_" + str(bin_x) : result.GetBinContent(bin_x+1)})
  
    hist_name = variable + "_" + sample
    if normalise:
	hist_name = "normalised_"+variable + "_" + sample
    if use_prefit:
        hist_name = hist_name + "_prefit"

    with open(file_path + hist_name + "_"+channel+".json", 'w') as f :
	if not config.QUIET:
	    print "FILE OPEN",f
        string = json.dumps(data, ensure_ascii=False)
        f.write(string)

    return

def generate_json_covariance(variable, syst_name, nominal, matrix, file_path = "./"):

    """ Function to generate JSON file """

    syst_type = get_systematic_type(syst_name)

    ###--- Construct output JSON file --###
    data = {"VARIABLE"   : variable,
      #      "LATEX"      : get_latex_name(variable),
            "SYSTEMATIC" : syst_name.replace("_up", "").replace("_UP",""),
            "TYPE"       : syst_type,
            "NBINS"      : nominal.GetNbinsX(),
            }

    ###-- Determine Covariance --###
    for i in range(0, nominal.GetNbinsX()):
        for j in range(0, nominal.GetNbinsX()):
            covariance = matrix[i,j]
            
            data.update({"BIN_" + str(i) + "_" + str(j) + "_COVA": covariance})
            
    hist_name = variable + "_" + syst_name
    if normalise:
	 hist_name = "normalised_"+ hist_name 
    if use_prefit:
        hist_name = hist_name + "_prefit"

    with open(file_path + hist_name +"_"+channel+"_covariance.json", 'w') as f :
	if not config.QUIET:
	    print "FILE OPEN",f
        string = json.dumps(data, ensure_ascii=False)
        f.write(string)

def generate_json_correlation(variable, syst_name, nominal, matrix, file_path = "./"):

    """ Function to generate JSON file """

    ###--- Construct output JSON file --###
    data = {"VARIABLE"   : variable,
            "SYSTEMATIC" : "STAT_COVARIANCE",
            "NBINS"      : nominal.GetNbinsX(),
            }

    ###-- Systematic uncertainties for each bin --###
    errors = []
    for i in range(0, nominal.GetNbinsX()):
        errors.append(matrix(i,i)**0.5)

    ###-- Determine Correlations --###
    for i in range(0, nominal.GetNbinsX()):
        for j in range(0, nominal.GetNbinsX()):

            correlation = 0.
            if not errors[i] == 0 and not errors[j] == 0:
                correlation = matrix(i,j)/(errors[i]*errors[j])
            
            data.update({"BIN_" + str(i) + "_" + str(j) + "_CORR": correlation})
            
    hist_name = variable + "_" + syst_name
    if normalise:
	 hist_name = "normalised_"+ hist_name 
    if use_prefit:
        hist_name = hist_name + "_prefit"

    with open(file_path + hist_name +"_"+channel+"_correlation.json", 'w') as f :
	if not config.QUIET:
	    print "FILE OPEN",f
        string = json.dumps(data, ensure_ascii=False)
        f.write(string)



def generate_json(variable, syst_name, nominal, systematic_up, systematic_down, file_path = "./"):

    """ Function to generate JSON file """

    ###--- Determine what type of systematic this is --###
#    from uncertainty_handler_new import get_systematic_type
    syst_type = get_systematic_type(syst_name)

    ###--- Construct output JSON file --###
    data = {"VARIABLE"   : variable,
      #      "LATEX"      : get_latex_name(variable),
            "SYSTEMATIC" : syst_name.replace("_up", "").replace("_UP",""),
            "TYPE"       : syst_type,
            "NBINS"      : nominal.GetNbinsX(),
            }

    ###--- +/- sign in systematic indicates if it should be \pm or \mp in tables ---###
    for bin_x in range(0, nominal.GetNbinsX()):
        syst_up      = systematic_up.GetBinContent(bin_x+1) #- nominal.GetBinContent(bin_x+1)
        syst_down    = systematic_down.GetBinContent(bin_x+1)# - nominal.GetBinContent(bin_x+1)
        if syst_type == "NOMINAL":
            syst_up   = nominal.GetBinError(bin_x+1)
            syst_down = nominal.GetBinError(bin_x+1)
        
        largest_syst = syst_up
        syst_sym     = 0
        if abs(syst_down) > abs(syst_up):
            largest_syst = syst_down

        if syst_up > 0 and syst_down < 0:
            syst_sym = abs(largest_syst)
        elif syst_up < 0 and syst_down > 0:
            syst_sym = -1 * abs(largest_syst)
        elif syst_up == syst_down: ###-- e.g. JER --###
            if syst_up > 0:
                syst_sym = abs(largest_syst)
            else:
                syst_sym = -1 * abs(largest_syst)
        else: ### Probably a fucked-up systematic ###
            syst_sym = largest_syst

        data.update({"BIN_" + str(bin_x) + "_UP"   : syst_up})
        data.update({"BIN_" + str(bin_x) + "_DOWN" : syst_up})
        data.update({"BIN_" + str(bin_x) + "_SYMM" : syst_sym})

        rel_syst_up    = 0.
        rel_syst_down  = 0.
        rel_syst_sym   = 0.

        if not nominal.GetBinContent(bin_x) == 0:
            rel_syst_up   = syst_up   / nominal.GetBinContent(bin_x+1)
            rel_syst_down = syst_down / nominal.GetBinContent(bin_x+1)
            rel_syst_sym  = syst_sym  / nominal.GetBinContent(bin_x+1)
        
        data.update({"BIN_" + str(bin_x) + "_REL_UP"   : rel_syst_up})
        data.update({"BIN_" + str(bin_x) + "_REL_DOWN" : rel_syst_up})
        data.update({"BIN_" + str(bin_x) + "_REL_SYMM" : rel_syst_sym})        

    #pprint(data)
#    if config.normalise:
#	variable = variable + "_normalised"
    hist_name = variable + "_" + syst_name.replace("_up", "").replace("_UP","").replace("_1up","").replace("_Up","")
    if normalise:
	hist_name = "normalised_"+hist_name
    if use_prefit:
        hist_name = hist_name + "_prefit"

    with open(file_path + hist_name + "_"+channel+".json", 'w') as f :
	if not config.QUIET:
	    print "FILE OPEN",f
        string = json.dumps(data, ensure_ascii=False)
        f.write(string)


def run_number_tree(name):

    """ Function to get run number from DESY file name 

    assumes format of "something_XXXXXX(a).root"
    """

    print name
    string = str(name)

    if "data.root" in string:
        return "data"
    else:
        index1 = string.find(".root")
        run_number = string[index1-6:index1]

        if "a.root" in name:
            run_number =  string[index1-7:index1]

        return run_number


def calculate_pulls(profile, name, testing, obs, channel):
    
    """ Function to calculate pulls from a 2D histogram """

    from ROOT import kRed, kBlue, TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership
    import atlas_labels as al
    from observable import Observable
    import os
    import sys

    gROOT.SetBatch(True)

    dir_path = "./PullTests_optimised/"
    if not os.path.isdir(dir_path):
        os.mkdir(dir_path)

    ###-- Configure the style to account for the z-axis labels --###
    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.15)
    AtlasStyle.SetPadBottomMargin( 0.20)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()
    al.set_palette("green",99)

    mean = profile.ProjectionX("Mean "+str(name),1,1)
    mean.Reset()

    x_title = obs.parton_axis_name
    x_title = x_title.replace("Parton-level", "")
    x_title = x_title.replace("[GeV]", "")
    x_title = x_title.replace("[rad]", "")

  #  mean.GetXaxis().SetTitle("Bin Number (" + x_title +")")
    mean.GetXaxis().SetTitle("Bin of "+x_title+" distribution")
    mean.GetXaxis().CenterLabels()
    mean.GetYaxis().SetTitle("Pull figure of merit")
    mean.SetLineColor(kRed+2)
    mean.SetMarkerColor(kRed+2)
    mean.SetLineWidth(2)

    pulls = profile.ProjectionX("Pull "+str(name),1,1)
    pulls.Reset()
    pulls.GetYaxis().SetTitle("Figure of merit")
    pulls.SetLineColor(kBlue+2)
    pulls.SetMarkerColor(kBlue+2)
    pulls.SetLineWidth(2)
    
    c1 = TCanvas()
    c1.SetRightMargin(0.05)
    
    for bin_x in range(1, profile.GetNbinsX()+1):
        print "Calculating "+str(name)+" Pulls"
        hist = profile.ProjectionY("Bin "+str(bin_x), bin_x, bin_x)
        hist.Fit("gaus")
        hist.GetYaxis().SetTitle("Entries")
        hist.GetXaxis().SetTitle("( unfolded - truth ) / #sigma( unfolded ")
        hist.SetLineWidth(2)
        hist.SetFillColor(kBlue-9)
        hist.SetLineColor(1)
        fcn = hist.GetFunction("gaus")
        if not fcn == None:
            fcn.SetLineWidth(2)
            fcn.SetLineColor(2)
            mean.SetBinContent(  bin_x, fcn.GetParameter(1))
            mean.SetBinError(    bin_x, fcn.GetParError(1))
            pulls.SetBinContent( bin_x, fcn.GetParameter(2)) ### You can use RMS or the function parameter, shouldn't matter if your pulls are gaussian
            pulls.SetBinError(   bin_x, fcn.GetParError(2))
            #pulls.SetBinContent( bin_x, hist.GetRMS())
            #pulls.SetBinError(   bin_x, hist.GetRMSError())
        hist.SetMaximum(hist.GetMaximum()*1.5)
        hist.Draw()
#        al.make_ATLAS_label( 0.20, 0.88,  1, c1, 0.035, "  Preliminary Simulation")
#        al.make_ATLAS_string( 0.22, 0.83, al.CME_STRING, 0.042)
	make_ATLAS_label( 0.22, 0.88,  1, c1, 0.042, ATLAS_INT)
	
	legend2 = TLegend(0.22,0.70,0.40,0.85)
        legend2.SetTextSize(0.035)
	legend2.AddEntry(0,"#bf{#sqrt{s}=13TeV}", "")
        if channel == "sinlepton":
           legend2.AddEntry(0,"#bf{single lepton channel}", "")
        else:
           legend2.AddEntry(0,"#bf{"+channel+" channel}", "")
	legend2.Draw("same")
        c1.Print(dir_path + "/" + str(name)+"_bin_"+str(bin_x)+"_pull.pdf")

        legend = TLegend(0.60,0.70,0.85,0.85)
       # if name.find("parton"):
       #     legend.SetHeader("Parton level")
       # if name.find("particle"):
       #     legend.SetHeader("Particle level")
        legend.AddEntry(mean,  "#bf{Pull Mean}")
        legend.AddEntry(pulls, "#bf{Pull Width}")
        legend.SetFillColor(0)
        legend.SetLineColor(0)
        legend.SetTextSize(0.035)

    #    legend2 = TLegend(0.22,0.75,0.40,0.83)
    #    legend2.SetTextSize(0.035)
#	if channel == "sinlepton":
#	   legend2.AddEntry(0,"#bf{single lepton channel}", "")
#	else:
 #          legend2.AddEntry(0,"#bf{"+channel+" channel}", "")
#
    line_mean = TLine(mean.GetXaxis().GetBinLowEdge(1), 0., mean.GetXaxis().GetBinUpEdge(mean.GetNbinsX()), 0.0)
    line_mean.SetLineColor(2)
    line_mean.SetLineWidth(1)
    line_mean.SetLineStyle(2)
    line_width = TLine(mean.GetXaxis().GetBinLowEdge(1), 1.,mean.GetXaxis().GetBinUpEdge(mean.GetNbinsX()), 1.0)
    line_width.SetLineColor(4)
    line_width.SetLineWidth(2)
    line_width.SetLineStyle(1)
    
    mean.SetMaximum(5.)
    mean.SetMinimum(-2.)

    mean.Draw()
    if not obs == 0:
        if obs.double_differential:
            points = obs.get_boundary_points()
            for boundary in points:
               x_position = boundary
               new_line = TLine(x_position, -2, x_position, 5)
               print "X position",x_position
               SetOwnership(new_line, 0)
               new_line.SetLineColor(1)
               new_line.SetLineStyle(2)
               new_line.Draw("SAME") 
            #for i in range(0,len(obs.secondary_reco_projections)-1):
            #    x_position = (mean.GetNbinsX()/len(obs.secondary_reco_projections))*(i+1)
            #    new_line = TLine(x_position, -2, x_position, 5)
            #    print "X position",x_position
            #    SetOwnership(new_line, 0)
            #    new_line.SetLineColor(1)
            #    new_line.SetLineStyle(2)
            #    new_line.Draw("SAME")

             
            mean.GetXaxis().SetTitleOffset(1.8)

            label_counter = 0
            nbins   = mean.GetNbinsX()
            nlabels = float(len(obs.secondary_labels))
            label_bin = int(((1./nlabels)*nbins)/2. + 0.5)
            for bin_x in range(1, mean.GetNbinsX()):
                if bin_x == label_bin:
                    mean.GetXaxis().SetBinLabel(bin_x, obs.secondary_labels[label_counter])
                    label_counter = label_counter + 1
                    label_bin = label_bin + int((1./nlabels)*nbins)
                else:
                    mean.GetXaxis().SetBinLabel(bin_x, "")

    mean.Draw("SAME")
 #   line_mean.Draw("SAME")
 #   line_width.Draw("SAME")
    mean.Draw("PE HIST SAME")
    pulls.Draw("PE HIST SAME")
    make_ATLAS_label( 0.22, 0.88,  1, c1, 0.042, ATLAS_INT)
  #  al.make_ATLAS_string( 0.22, 0.83, al.CME_STRING, 0.042)
    legend.Draw("SAME")
    legend2.Draw("same")

   # al.make_ATLAS_label( 0.20, 0.87,  1, c1, 0.035, "  Preliminary Simulation")
        
    c1.Print(dir_path + "/" + str(name) + "_summary_pull.pdf")
################## Acceptance ###################################

def draw_acceptance(truth, allgen, obs, level):


    """ function to draw efficiency and acceptance plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import atlas_labels as al
    from observable import Observable
    import os
    import sys

    TH1.SetDefaultSumw2()
    gROOT.SetBatch(True)

    dir_path = "./EffPlots"
    if not os.path.isdir(dir_path):
        os.mkdir(dir_path)

    name = obs.name

    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.05)
    AtlasStyle.SetPadBottomMargin( 0.20)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()


#    projectionX = migration.ProjectionX()  #Npart_reco
#    projectionX.Divide(nominal)  #nominal is Nreco

#    projectionY = migration.ProjectionY()
#    truth.Divide(projectionY)

    acceptance = truth.Clone("acceptance")
#    efficiency = projectionX.Clone("efficiency")

    c1 = TCanvas()
    gPad.SetTicky(0)
    gPad.SetTickx(0)

#    eff_label = "#epsilon _{i} ^{fid}"
#    eff_label_2 = "N_{reco ^ particle} / N_{reco}"
    acc_label = "#epsilon _{i}"
    acc_label_2 = "N_{particle} / N_{reco ^ particle}"
    legend_header = "Particle level"
    if "parton" in level:
#        eff_label.replace("particle", "parton")
        acc_label.replace("particle", "parton")
        legend_header = "Parton level"



    acceptance.GetXaxis().SetLabelOffset(999)
    acceptance.GetXaxis().SetLabelSize(0)
    acceptance.GetYaxis().SetLabelSize(0.06)
    acceptance.GetYaxis().SetTitleOffset(0.7)
    acceptance.GetYaxis().SetTitleSize(0.07)
    acceptance.GetXaxis().SetTitle("")
    acceptance.GetYaxis().SetTitle(acc_label)
    acceptance.SetLineWidth(3)
    acceptance.SetMaximum(acceptance.GetMaximum()*1.1)
    acceptance.SetMinimum(acceptance.GetMinimum()*0.9)

#    efficiency.SetLineWidth(3)
#    axis_title = efficiency.GetXaxis().GetTitle()
#    axis_title.replace("Reconstructed-level", "")
#    efficiency.GetXaxis().SetTitle(axis_title)
#    efficiency.GetYaxis().SetTitle(eff_label)
#    efficiency.GetYaxis().SetLabelSize(0.06)
#    efficiency.GetXaxis().SetLabelSize(0.06)
#    efficiency.GetXaxis().SetTitleSize(0.07)
#    efficiency.GetYaxis().SetTitleSize(0.07)
#    efficiency.GetYaxis().SetTitleOffset(0.7)
#    efficiency.GetXaxis().SetTitleOffset(1.1)
#    efficiency.SetMaximum(efficiency.GetMaximum()*1.1)
#    efficiency.SetMinimum(efficiency.GetMinimum()*0.9)


    p1 = TPad("p1", "p1", 0.0, 0.5, 1.0, 1.0)
#    p2 = TPad("p2", "p2", 0.0, 0.0, 1.0, 0.5)
    p1.SetTopMargin(0.19)
    p1.SetBottomMargin(0.05)
#    p2.SetTopMargin(0.01)
#    p2.SetBottomMargin(0.25)
    p1.Draw()
#    p2.Draw()

    p1.cd()
    acceptance.Draw()

    if not obs == 0:
        if obs.double_differential:
            for i in range(0,len(obs.secondary_reco_projections)-1):
                x_position = (acceptance.GetNbinsX()/len(obs.secondary_reco_projections))*(i+1)
                new_line = TLine(x_position, acceptance.GetMinimum(), x_position, acceptance.GetMaximum())
                SetOwnership(new_line, 0)
                new_line.SetLineColor(1)
                new_line.SetLineStyle(2)
                new_line.Draw("SAME")

    acceptance.Draw("PE HIST SAME")

    al.make_ATLAS_label( 0.55, 0.83,  1, c1, 0.06, "Preliminary Simulation")
    al.make_ATLAS_string( 0.3, 0.83, legend_header, 0.06 )


#    p2.cd()
#    efficiency.Draw()

#    if not obs == 0:
#        if obs.double_differential:
#            for i in range(0,len(obs.secondary_reco_projections)-1):
#                x_position = (efficiency.GetNbinsX()/len(obs.secondary_reco_projections))*(i+1)
#                new_line = TLine(x_position, efficiency.GetMinimum(), x_position, efficiency.GetMaximum())
#                SetOwnership(new_line, 0)
#                new_line.SetLineColor(1)
#                new_line.SetLineStyle(2)
#                new_line.Draw("SAME")

#            efficiency.GetXaxis().SetLabelOffset(0.01)
#            efficiency.GetXaxis().SetTitle(obs.latex_name)
#            efficiency.GetXaxis().SetTitleOffset(1.85)

#            label_counter = 0
#            nbins   = acceptance.GetNbinsX()
#            nlabels = float(len(obs.secondary_labels))
#            label_bin = int(((1./nlabels)*nbins)/2. + 0.5)
#            for bin_x in range(1, acceptance.GetNbinsX()):
#                if bin_x == label_bin:
#                    efficiency.GetXaxis().SetBinLabel(bin_x, obs.secondary_labels[label_counter])
#                    label_counter = label_counter + 1
#                    label_bin = label_bin + int((1./nlabels)*nbins)
#                else:
#                    efficiency.GetXaxis().SetBinLabel(bin_x, "")

#    efficiency.Draw("PE HIST SAME")

    c1.Print(dir_path + "/" + str(name) + "_" + level + "_accept.pdf")



#####################################################
def draw_eff_plots(nominal, truth, migration, obs, level):

    """ function to draw efficiency and acceptance plots """

    from ROOT import TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership, TPad, gPad
    import atlas_labels as al
    from observable import Observable
    import os
    import sys

    TH1.SetDefaultSumw2()
    gROOT.SetBatch(True)

    dir_path = "./EffPlots"
    if not os.path.isdir(dir_path):
        os.mkdir(dir_path)

    name = obs.name

    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.05)
    AtlasStyle.SetPadBottomMargin( 0.20)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()

    projectionX = migration.ProjectionX()  #Npart_reco
    projectionX.Divide(nominal)  #nominal is Nreco

    projectionY = migration.ProjectionY()
    truth.Divide(projectionY)
    
    acceptance = truth.Clone("acceptance")
    efficiency = projectionX.Clone("efficiency")
 
    c1 = TCanvas()
    gPad.SetTicky(0)
    gPad.SetTickx(0)

    eff_label = "#epsilon _{i} ^{fid}"
    eff_label_2 = "N_{reco ^ particle} / N_{reco}"
    acc_label = "#epsilon _{i}"
    acc_label_2 = "N_{particle} / N_{reco ^ particle}"
    legend_header = "Particle level"
    if "parton" in level:
        eff_label.replace("particle", "parton")
        acc_label.replace("particle", "parton")
        legend_header = "Parton level"

    

    acceptance.GetXaxis().SetLabelOffset(999)
    acceptance.GetXaxis().SetLabelSize(0)
    acceptance.GetYaxis().SetLabelSize(0.06)
    acceptance.GetYaxis().SetTitleOffset(0.7)
    acceptance.GetYaxis().SetTitleSize(0.07)
    acceptance.GetXaxis().SetTitle("")
    acceptance.GetYaxis().SetTitle(acc_label)
    acceptance.SetLineWidth(3)
    acceptance.SetMaximum(acceptance.GetMaximum()*1.1)
    acceptance.SetMinimum(acceptance.GetMinimum()*0.9)

    efficiency.SetLineWidth(3)
    axis_title = efficiency.GetXaxis().GetTitle()
    axis_title.replace("Reconstructed-level", "")
    efficiency.GetXaxis().SetTitle(axis_title)
    efficiency.GetYaxis().SetTitle(eff_label)
    efficiency.GetYaxis().SetLabelSize(0.06)
    efficiency.GetXaxis().SetLabelSize(0.06)
    efficiency.GetXaxis().SetTitleSize(0.07)
    efficiency.GetYaxis().SetTitleSize(0.07)
    efficiency.GetYaxis().SetTitleOffset(0.7)
    efficiency.GetXaxis().SetTitleOffset(1.1)
    efficiency.SetMaximum(efficiency.GetMaximum()*1.1)
    efficiency.SetMinimum(efficiency.GetMinimum()*0.9)


    p1 = TPad("p1", "p1", 0.0, 0.5, 1.0, 1.0)
    p2 = TPad("p2", "p2", 0.0, 0.0, 1.0, 0.5)
    p1.SetTopMargin(0.19)
    p1.SetBottomMargin(0.05)
    p2.SetTopMargin(0.01)
    p2.SetBottomMargin(0.25)
    p1.Draw()
    p2.Draw()

    p1.cd()
    acceptance.Draw()

    if not obs == 0:
        if obs.double_differential:
            for i in range(0,len(obs.secondary_reco_projections)-1):
                x_position = (acceptance.GetNbinsX()/len(obs.secondary_reco_projections))*(i+1)
                new_line = TLine(x_position, acceptance.GetMinimum(), x_position, acceptance.GetMaximum())
                SetOwnership(new_line, 0)
                new_line.SetLineColor(1)
                new_line.SetLineStyle(2)
                new_line.Draw("SAME")


    acceptance.Draw("PE HIST SAME")

    al.make_ATLAS_label( 0.55, 0.83,  1, c1, 0.06, "Preliminary Simulation")
    al.make_ATLAS_string( 0.3, 0.83, legend_header, 0.06 )

    p2.cd()
    efficiency.Draw()

    if not obs == 0:
        if obs.double_differential:
            for i in range(0,len(obs.secondary_reco_projections)-1):
                x_position = (efficiency.GetNbinsX()/len(obs.secondary_reco_projections))*(i+1)
                new_line = TLine(x_position, efficiency.GetMinimum(), x_position, efficiency.GetMaximum())
                SetOwnership(new_line, 0)
                new_line.SetLineColor(1)
                new_line.SetLineStyle(2)
                new_line.Draw("SAME")

            efficiency.GetXaxis().SetLabelOffset(0.01)
            efficiency.GetXaxis().SetTitle(obs.latex_name)
            efficiency.GetXaxis().SetTitleOffset(1.85)

            label_counter = 0
            nbins   = acceptance.GetNbinsX()
            nlabels = float(len(obs.secondary_labels))
            label_bin = int(((1./nlabels)*nbins)/2. + 0.5)
            for bin_x in range(1, acceptance.GetNbinsX()):
                if bin_x == label_bin:
                    efficiency.GetXaxis().SetBinLabel(bin_x, obs.secondary_labels[label_counter])
                    label_counter = label_counter + 1
                    label_bin = label_bin + int((1./nlabels)*nbins)
                else:
                    efficiency.GetXaxis().SetBinLabel(bin_x, "")

    efficiency.Draw("PE HIST SAME")

    c1.Print(dir_path + "/" + str(name) + "_" + level + "_eff.pdf")
            

def calc_iter_test(chi2_numbers, bin_rms_histograms, obs, n_iter, truth_level,  dir_path, channel):
    from ROOT import TH1D, kAzure, kViolet, kBlue, TLegend, TLine, TCanvas, TH2D, gROOT, TCanvas, kGray, TLine, SetOwnership
    import atlas_labels as al
    from observable import Observable
    import os
    import sys

#    from numpy import std, mean

    TH1.SetDefaultSumw2()
    gROOT.SetBatch(True)

    AtlasStyle = al.atlasStyle()
    AtlasStyle.SetPadTopMargin(    0.05)
    AtlasStyle.SetPadRightMargin(  0.05)
    AtlasStyle.SetPadBottomMargin( 0.20)
    AtlasStyle.SetPadLeftMargin(   0.15)
    gROOT.SetStyle("ATLAS")
    gROOT.ForceStyle()
    al.set_palette("green",99)

    hist_name = obs.name
    name = obs.latex_name.replace(" [GeV]", "")

    dir_path = "./IterTests"
    if not os.path.isdir(dir_path):
        os.mkdir(dir_path)

    c1 = TCanvas()
    SetOwnership(c1, 0)

    hist_2d = TH2D("hist_2d", ";Number of iterations " + name + "; Chi2/NDF", n_iter, 0, n_iter, 100, 0, 20)

    for bin_number in range(0, len(bin_rms_histograms)):
        rms_hist = TH1D("bin_" + str(bin_number) + "_" + hist_name, ";Iterations for " + name + " Bin " + str(bin_number+1) + "; (unfolded - truth) / truth", n_iter, 0, n_iter)
        sig_hist = TH1D("bin_" + str(bin_number) + "_" + hist_name, "", n_iter, 0, n_iter)

        for iter_number in range(0, n_iter):
            if len(bin_rms_histograms[bin_number][iter_number])==0:
                continue

       #     mean_x = mean(bin_rms_histograms[bin_number][iter_number])
            max_x  = max(bin_rms_histograms[bin_number][iter_number])
            min_x  = min(bin_rms_histograms[bin_number][iter_number])

            edge = abs(max_x)
            hist = TH1D("temp_hist_" + str(bin_number) + "_" + str(iter_number), ";RMS of bin " + str(bin_number+1) + " at iteration" + str(iter_number+1), 10, -edge, edge)
            for i in bin_rms_histograms[bin_number][iter_number]:
                hist.Fill(i)
            hist.Draw()

            fit_result = hist.Fit("gaus", "S")                                           

            hist.Draw()
            rms_hist.SetBinContent(iter_number, fit_result.Parameter(1))
            rms_hist.SetBinError(iter_number, hist.GetRMS())
            sig_hist.SetBinContent(iter_number, fit_result.Parameter(2))
            sig_hist.SetBinError(iter_number, fit_result.ParError(2))

        rms_hist.SetMaximum(0.25)
        rms_hist.SetMinimum(-0.25)
        rms_hist.Draw()
        al.make_ATLAS_label( 0.20, 0.87,  1, c1, 0.04, "Preliminary Simulation")
        c1.Print(dir_path + "/RMS_" + hist_name + "_bin_" + str(bin_number+1) + "_" + truth_level +"_"+channel+ ".pdf")

    par0 = []
    par1 = []
    par2 = []
    par3 = []
    par4 = []

    histograms = []

    function_name = "pol6"
    for iterations in range(0, n_iter):

  #      mean_x = mean(chi2_numbers[iterations])
        max_x  = max(chi2_numbers[iterations])
        min_x  = min(chi2_numbers[iterations])

        edge = abs(max_x)
        if abs(min_x) > abs(max_x):
            edge = min_x

        hist   = TH1D("chi_hist_" + str(iterations), ";#chi^{2} / NDF  " + name , 40, 0., 20.)
        for i in chi2_numbers[iterations]:
            hist.Fill(i)
            hist_2d.Fill(iterations, i)

        hist.SetMaximum(hist.GetMaximum()*7)
        hist.SetLineColor(iterations+2)
        hist.SetMarkerColor(iterations+2)
        hist.SetMarkerSize(0)
        histograms.append(hist.Clone(id_generator()))

    legend = TLegend(0.7, 0.65, 0.85, 0.9)
    legend.SetHeader("Particle level")
    if "parton" in truth_level:
        legend.SetHeader("Parton level")
    legend.SetFillColor(0)
    legend.SetLineColor(0)
    legend.SetTextSize(0.025)

    for i in range(0, len(histograms)):
        if i == 0:
            histograms[i].Draw("HIST")
            legend.AddEntry(histograms[i], "Iteration "+str(i+1), "L")
        elif i == 2 or i == 5:
            histograms[i].Draw("HIST SAME")
            legend.AddEntry(histograms[i], "Iteration "+str(i+1), "L")
    legend.Draw("SAME")

    al.make_ATLAS_label( 0.20, 0.85,  1, c1, 0.04, "  Preliminary Simulation")
    c1.Print(dir_path + "/iterations_"+hist_name+"_"+truth_level+"_"+channel+".pdf")

    c1.SetRightMargin(0.15)
    hist_2d.GetXaxis().CenterLabels()
    line = TLine(hist.GetXaxis().GetBinLowEdge(1), 1., hist.GetXaxis().GetBinUpEdge(hist.GetNbinsX()), 1.)
    line.SetLineStyle(2)
    line.SetLineWidth(2)
    line.SetLineColor(2)
    hist_2d.Draw("COLZ")
    line.Draw("SAME")

    al.make_ATLAS_label( 0.20, 0.87,  1, c1, 0.04, "  Preliminary Simulation")
    c1.Print(dir_path + "/summary_iterations_"+hist_name+"_"+truth_level+"_"+channel+".pdf")

    mean = TH1D("mean", "mean", 20, 0, 20)
    rms  = TH1D("rms",  "rms",  20, 0, 20)
 
    for bin_x in range(1, hist_2d.GetNbinsX()+1):
        projection = hist_2d.ProjectionY("Bin " + str(bin_x), bin_x, bin_x)
        projection.Fit("gaus")
        fcn = projection.GetFunction("gaus")
        if not fcn == None:
            fcn.SetLineWidth(2)
            fcn.SetLineColor(2)
            mean.SetBinContent(bin_x, fcn.GetParameter(1))
            mean.SetBinError(  bin_x, fcn.GetParError(1))
            rms.SetBinContent( bin_x, fcn.GetParameter(2))
            rms.SetBinError(   bin_x, fcn.GetParError(2))

    mean.SetMinimum(-2.0*mean.GetMinimum())
    mean.SetMaximum(mean.GetMaximum()*3.0)
    mean.SetLineColor(kAzure+2)
    mean.SetMarkerColor(kAzure+2)
    mean.GetXaxis().SetTitle("Iterations")
    mean.GetYaxis().SetTitle("Chi2/NDF")
    mean.Draw()
    rms.SetLineColor(kViolet-5)
    rms.SetMarkerColor(kViolet-5)
    rms.Draw("SAME")

    al.make_ATLAS_label( 0.20, 0.87,  1, c1, 0.035, "  Preliminary Simulation")
    al.make_ATLAS_string(0.60, 0.87, truth_level + " level", 0.035)

    legend = TLegend(0.65,0.25,0.80,0.40)
    legend.SetHeader(name)
    legend.AddEntry(mean,  "Mean", "L")
    legend.AddEntry(rms,   "RMS", "L")
    legend.SetFillColor(0)
    legend.SetLineColor(0)
    legend.SetTextSize(0.03)
    legend.Draw("SAME")

    c1.Print(dir_path + "/chi2_iterations_"+hist_name+"_"+truth_level+"_"+channel+".pdf")

    
   

