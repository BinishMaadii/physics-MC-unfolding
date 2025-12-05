####
# python band. py obs ph_pt
#####

from ROOT import *
import unfold_config as config
from unfold_config import *
import unfold_helper as uh
import atlas_labels_13 as al
import json
import os
import sys
import math

al.atlasStyle()
#gROOT.SetBatch(True)
gROOT.SetStyle("ATLAS")
gROOT.ForceStyle()
gROOT.SetBatch(kTRUE)
gStyle.SetErrorX(0.0001)

###-- Config options (can be overwritten by args) --###
observables    = config.OBSERVABLES
lumi           = config.LUMINOSITY
channel        = CHANNELS
arguments      = sys.argv
n_iter  = config.NUMBER_OF_ITERATIONS
normalise= config.normalise

channel_name = channel

if channel == "sinlepton": channel_name ="single lepton"
if channel == "dilepton": channel_name ="dilepton"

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

def write_header(output_tex_file):
        """ Common functon to write out the header to a LaTeX table """
        table_string = "\\begin{tabular}{l "
        obs_title_name = ""
        if obs.name == "dR_lep_ph":
            obs_title_name = "\\DRlph"
        elif obs.name == "dEta_lep":  
            obs_title_name = "\\Detall"
        elif obs.name == "dPhi_lep":  
            obs_title_name = "\\Dphill"
        else:
            obs_title_name = obs.mpl_xaxis
        header_line = " " + obs_title_name
        head = "absolute cross-section [fb]"
	if normalise:
		head = "normalised cross-section"
	
        for i in range(0, 2):
                table_string = table_string + " c "

        header_line =  header_line  + " & " +  head

        table_string = table_string + "}\n"
        ###-- Write to file -- ###
        header_line = header_line + "\\\\\n"
#        output_tex_file.write("\\begin{table}[h]\n")
        output_tex_file.write("\\begin{table}\n")
        output_tex_file.write("\\scriptsize\n")
	output_tex_file.write("\\centering\n")
        precross_name= "absolute"
        if normalise:
              precross_name= "normalised"
        obs_caption_name = "" 
        if obs.name == "dR_lep_ph":
            obs_caption_name = "\\DRlph"
        elif obs.name == "dEta_lep":  
            obs_caption_name = "\\Detall"
        elif obs.name == "dPhi_lep":  
            obs_caption_name = "\\Dphill"
        else:
            obs_caption_name = obs.mpl
        output_tex_file.write("\\caption{The "+precross_name+" differential cross-section in "+obs_caption_name+" bins, obtained using the iterative Bayesian method. The first and second associated uncertainties are the statistical and the systematic uncertainty, respectively.}\n")
#        output_tex_file.write("\\scalebox{0.8}{\n")
        output_tex_file.write(table_string)
        output_tex_file.write(" \\toprule \n")
        output_tex_file.write(header_line)
        return

def write_header_comp(output_tex_file):
        """ Common functon to write out the header to a LaTeX table """

        table_string = "\\begin{tabular}{l "
        obs_title_name = ""
        if obs.name == "dR_lep_ph":
            obs_title_name = "\\DRlph"
        elif obs.name == "dEta_lep":  
            obs_title_name = "\\Detall"
        elif obs.name == "dPhi_lep":  
            obs_title_name = "\\Dphill"
        else:
            obs_title_name = obs.mpl_xaxis
        header_line = " " + obs_title_name
        head1 = "absolute cross-section"
	head2 = "normalised cross-section"  
	
        for i in range(0, 3):
                table_string = table_string + " c "

        header_line =  header_line  + " & " +  head1  + " & " + head2

        table_string = table_string + "}\n"
        ###-- Write to file -- ###
        header_line = header_line + "\\\\\n"
        output_tex_file.write(table_string)
	output_tex_file.write(header_line)
        return

def draw_table(obs, h, stat_unc, syst_unc_up, syst_unc_down, typeData):
	tab_name = ""
	if normalise:
		tab_name = "normalised_"
        output_tex_file_name = "./Results_Step3/table_diffXsec_"+tab_name+typeData+"_"+obs.name+"_"+str(n_iter)+"itr_"+channel+".tex"

	print "save results to table"
	print output_tex_file_name

        output_tex_file      = open(output_tex_file_name, 'w')
        write_header(output_tex_file=output_tex_file)
        output_tex_file.write(" \\midrule \n")

	totalxsec_nominal      = 0
	totalxsec_up           = 0
	totalxsec_dn           = 0
	totalxsec_up_diff      = 0
	totalxsec_dn_diff      = 0
        for i in range(1,h.GetNbinsX()+1):
	   xsec = h.GetBinContent(i)
 	   totalxsec_nominal += xsec*h.GetBinWidth(i)
 	   totalxsec_up += (xsec + math.sqrt( pow((stat_unc.GetBinContent(i)*xsec/100), 2) + pow((syst_unc_up.GetBinContent(i)*xsec/100), 2) ) ) * h.GetBinWidth(i)
 	   totalxsec_dn += (xsec - math.sqrt( pow((stat_unc.GetBinContent(i)*xsec/100), 2) + pow((syst_unc_up.GetBinContent(i)*xsec/100), 2) ) ) * h.GetBinWidth(i)

	   if obs.name == "ph_pt":
               cont =  round(h.GetBinContent(i), 4)
               err = round(stat_unc.GetBinContent(i)*xsec/100, 4)
               err1 = round(syst_unc_up.GetBinContent(i)*xsec/100, 4)
	   elif obs.name == "dR_lep_ph":
               cont =  round(h.GetBinContent(i), 3)
               err = round(stat_unc.GetBinContent(i)*xsec/100, 3)
               err1 = round(syst_unc_up.GetBinContent(i)*xsec/100, 3)
	   else:
               cont =  round(h.GetBinContent(i), 2)
               err = round(stat_unc.GetBinContent(i)*xsec/100, 2)
               err1 = round(syst_unc_up.GetBinContent(i)*xsec/100, 2)
           if not normalise:
               if obs.name == "ph_pt": 
                    line  = " "+ str('{:.0f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.0f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:05.3f}'.format(round(cont, 3))) + " $\\pm$ " + str('{:.3f}'.format(round(err, 3))) + " $\\pm$ " + str('{:.3f}'.format(round(err1, 3))) + "\\\\ \n"
               elif obs.name == "ph_eta" or obs.name == "dR_lep_ph" or obs.name == "dPhi_lep": 
                   line  = " "+ str('{:.2f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.2f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:05.2f}'.format(round(cont, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err1, 2))) + "\\\\ \n"
               elif obs.name == "dEta_lep": 
                   line  = " "+ str('{:.1f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.1f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:05.2f}'.format(round(cont, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err1, 2))) + "\\\\ \n"
           else:
               if obs.name == "ph_pt": 
                    line  = " "+ str('{:.0f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.0f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:06.4f}'.format(round(cont, 4))) + " $\\pm$ " + str('{:.4f}'.format(round(err, 4))) + " $\\pm$ " + str('{:.4f}'.format(round(err1, 4))) + "\\\\ \n"
               elif obs.name == "ph_eta" or obs.name == "dPhi_lep": 
                   line  = " "+ str('{:.2f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.2f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:04.2f}'.format(round(cont, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err1, 2))) + "\\\\ \n"
               elif obs.name == "dR_lep_ph": 
                   line  = " "+ str('{:.2f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.2f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:05.3f}'.format(round(cont, 3))) + " $\\pm$ " + str('{:.3f}'.format(round(err, 3))) + " $\\pm$ " + str('{:.3f}'.format(round(err1, 3))) + "\\\\ \n"
               elif obs.name == "dEta_lep": 
                   line  = " "+ str('{:.1f}'.format(round(h.GetXaxis().GetBinLowEdge(i), 2))) + " -- " + str('{:.1f}'.format(round(h.GetXaxis().GetBinUpEdge(i), 2))) + " & "+ str('{:.2f}'.format(round(cont, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err, 2))) + " $\\pm$ " + str('{:.2f}'.format(round(err1, 2))) + "\\\\ \n"

           output_tex_file.write(line)
        if not normalise:
            totalxsec_up_diff = totalxsec_up - totalxsec_nominal
            totalxsec_dn_diff = totalxsec_nominal - totalxsec_dn
            output_tex_file.write(" \\midrule \n")
            output_tex_file.write(" Sum(cross-section per bin x bin width)" + " & "+ str(round(totalxsec_nominal,1)) + " $\\pm$ "  + str(round(totalxsec_up_diff, 1))  +"\\\\ " + "\n")
        output_tex_file.write(" \\bottomrule \n")
        output_tex_file.write("\\end{tabular}\n")
	output_tex_file.write("\\label{tab:unfold_result_"+tab_name+obs.name+"_"+channel+"}\n")
        output_tex_file.write("\\end{table}\n")
        output_tex_file.close()

for obs in observables:
	hist_name =obs.name
        histpre = ""
	if normalise:
              histpre = "_normalised"
    	input_file   = TFile("./backup_Results_Step2/"+obs.name+ histpre +"_uncertainties_" + channel + "_"+str(n_iter)+"itr"+".root", "READ")
        unfolding_train_file  = TFile("/afs/cern.ch/user/j/jmeshrek/public/forBinish/30_03_20_unfolding_inputs_rootfiles/PL5_emu_mc16ade_ttgamma_nominal_emuonly.410389.root", "READ")
	data = input_file.Get("data_unfolded")




        if obs.name == "ph_pt":
            theory_xsec_nlo = unfolding_train_file.Get("ph_pt_nlo_theory")
        elif obs.name == "ph_eta":
            theory_xsec_nlo = unfolding_train_file.Get("ph_eta_nlo_theory")
        if obs.name == "dR_lep_ph":
            theory_xsec_nlo = unfolding_train_file.Get("min_dRly_nlo_theory")
        if obs.name == "dPhi_lep":
            theory_xsec_nlo = unfolding_train_file.Get("dPhill_nlo_theory")
        if obs.name == "dEta_lep":
            theory_xsec_nlo = unfolding_train_file.Get("dEtall_nlo_theory")
        #Create Central-values histo and Set its BinContent from TGraphAsymmError
        hist_theory_xsec_nlo = data.Clone()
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

        hist_theory_xsec_nlo.SetLineColor(kBlue)
        hist_theory_xsec_nlo.SetMarkerStyle(22)





	truth_nominal = input_file.Get("theory_nominal")
	truth_ISRFSRUp = input_file.Get("theory_ISRFSRUp")
	truth_ISRFSRDn = input_file.Get("theory_ISRFSRDn")
	truth_PS = input_file.Get("theory_PS")
	truth_TTBar = input_file.Get("theory_TTBar")

	h_stat_rel = input_file.Get("stat_rel")
        h_syst_up_rel = input_file.Get("syst_up_rel")
        h_syst_down_rel = input_file.Get("syst_down_rel")
        h_tot_up_rel = input_file.Get("tot_up_rel")
        h_tot_down_rel = input_file.Get("tot_down_rel")

        draw_table(obs, data, h_stat_rel, h_syst_up_rel, h_syst_down_rel, "data")

	tX = []
        tY = []
        x_values_up = []
        x_values_down = []

        y_values_up = []
        y_values_down = []
        y_values_stat_up = []
        y_values_stat_down = []
	
	y_values_ratio_down = []
	y_values_ratio_up = []
	y_values_stat_ratio_down = []
        y_values_stat_ratio_up = []

	y_values_ratio2_down = []
	y_values_ratio2_up = []
	y_values_stat_ratio2_down = []
        y_values_stat_ratio2_up = []

	tNbins =  data.GetNbinsX()
        gr =  TGraphAsymmErrors(tNbins)
        gr_stat =  TGraphAsymmErrors(tNbins)
	gr_stat_ratio =  TGraphAsymmErrors(tNbins)
        gr_tot_ratio =  TGraphAsymmErrors(tNbins)
	gr_stat_ratio2 =  TGraphAsymmErrors(tNbins)
	gr_theory_ratio2 =  TGraphAsymmErrors(tNbins)
        gr_tot_ratio2 =  TGraphAsymmErrors(tNbins)
	gr.SetFillColor(kGray)
	gr_stat.SetFillColor(kGray+1)
	gr_tot_ratio.SetFillColor(kGray)
	gr_stat_ratio.SetFillColor(kGray+1)
	gr_tot_ratio2.SetFillColor(kGray)
	gr_stat_ratio2.SetFillColor(kGray+1)
	gr_theory_ratio2.SetFillColor(kBlue)


        for  iBin in xrange(tNbins):
                tHistBin=iBin+1

		tX.append(data.GetXaxis().GetBinCenter(tHistBin))
                tY.append(data.GetBinContent(tHistBin))

                x_values_down.append(tX[iBin]-data.GetXaxis().GetBinLowEdge(tHistBin))
                x_values_up.append(data.GetXaxis().GetBinUpEdge(tHistBin))

                y_values_down.append(h_tot_down_rel.GetBinContent(tHistBin)*data.GetBinContent(tHistBin)/100.)
                y_values_up.append(h_tot_up_rel.GetBinContent(tHistBin)*data.GetBinContent(tHistBin)/100.)
		y_values_stat_down.append(h_stat_rel.GetBinContent(tHistBin)*data.GetBinContent(tHistBin)/100.)
                y_values_stat_up.append(h_stat_rel.GetBinContent(tHistBin)*data.GetBinContent(tHistBin)/100.)

                y_values_ratio_down.append(y_values_down[iBin]/tY[iBin])
                y_values_ratio_up.append(y_values_up[iBin]/tY[iBin])
                y_values_stat_ratio_down.append(y_values_stat_down[iBin]/tY[iBin])
                y_values_stat_ratio_up.append(y_values_stat_up[iBin]/tY[iBin])

                y_values_ratio2_down.append(y_values_down[iBin]/truth_nominal.GetBinContent(tHistBin))
                y_values_ratio2_up.append(y_values_up[iBin]/truth_nominal.GetBinContent(tHistBin))
                y_values_stat_ratio2_down.append(y_values_stat_down[iBin]/truth_nominal.GetBinContent(tHistBin))
                y_values_stat_ratio2_up.append(y_values_stat_up[iBin]/truth_nominal.GetBinContent(tHistBin))

        for  i in xrange(tNbins):
                gr.SetPoint(i, tX[i], tY[i])
                gr.SetPointError(i, x_values_down[i], x_values_down[i], y_values_down[i], y_values_up[i])
                gr_stat.SetPoint(i, tX[i], tY[i])
                gr_stat.SetPointError(i, x_values_down[i], x_values_down[i], y_values_stat_down[i], y_values_stat_up[i])

		gr_tot_ratio.SetPoint(i, tX[i], 1)
                gr_tot_ratio.SetPointError(i, x_values_down[i], x_values_down[i], y_values_ratio_down[i], y_values_ratio_up[i])
                gr_stat_ratio.SetPoint(i, tX[i], 1)
                gr_stat_ratio.SetPointError(i, x_values_down[i], x_values_down[i], y_values_stat_ratio_down[i], y_values_stat_ratio_up[i])

		gr_tot_ratio2.SetPoint(i, tX[i], data.GetBinContent(i+1)/truth_nominal.GetBinContent(i+1))
                gr_tot_ratio2.SetPointError(i, x_values_down[i], x_values_down[i], y_values_ratio2_down[i], y_values_ratio2_up[i])
                gr_stat_ratio2.SetPoint(i, tX[i],1 )
                gr_stat_ratio2.SetPointError(i, x_values_down[i], x_values_down[i], y_values_stat_ratio2_down[i], y_values_stat_ratio2_up[i])
                #Theory
                gr_theory_ratio2.SetPoint(i, tX[i], 1)
#                gr_theory_ratio2.SetPointError(i, x_values_down[i], x_values_down[i], theory_xsec_nlo.GetErrorYlow(i), theory_xsec_nlo.GetErrorYhigh(i))
                gr_theory_ratio2.SetPointError(i, x_values_down[i], x_values_down[i], theory_xsec_nlo.GetErrorYlow(i), theory_xsec_nlo.GetErrorYhigh(i))

	multi_graph_main    = TMultiGraph()
        multi_graph_ratio    = TMultiGraph()
        multi_graph_ratio2    = TMultiGraph()
        multi_graph_main.Add(gr)
        multi_graph_main.Add(gr_stat)
	multi_graph_ratio.Add(gr_tot_ratio)
	multi_graph_ratio.Add(gr_stat_ratio)
	multi_graph_ratio2.Add(gr_theory_ratio2)

	maximum = 0.
        minimum = 1000.
        for i in range(0, len(x_values_up)-1):
                x_values_up[i] = (tX[i] - x_values_up[i])
                if tY[i] > maximum:
                        maximum = tY[i]

                if tY[i] < minimum:
                        minimum = tY[i]

#        c1 = TCanvas("c", "c", 700, 700)
        c1 = TCanvas("c", "c", 600, 600)
        c1.cd()

	mainPad  = TPad("mainPad", "top",    0.0, 0.3, 1.0, 1.00) 
	ratioPad = TPad("ratioPad","bottom", 0.0, 0.0, 1.0, 0.3) 
        mainPad.SetBottomMargin(0.037)
        ratioPad.SetTopMargin(0.052)
        mainPad.Draw()    
  	ratioPad.Draw()
        if normalise:
	    mainPad  = TPad("mainPad", "top",    0.0, 0.4, 1.0, 1.00) 
	    ratioPad = TPad("ratioPad","bottom", 0.0, 0.18, 1.0, 0.39) 
            mainPad.SetBottomMargin(0.037)
            ratioPad.SetTopMargin(0.07)
            mainPad.Draw()    
  	    ratioPad.Draw()
	    ratioPad2 = TPad("ratioPad2","bottom2", 0.0, 0.00, 1.0, 0.22)    #lower ratio 
            ratioPad2.SetTopMargin(0.07)       #lower ratio
            ratioPad2.SetBottomMargin(0.45)    #lower ratio
  	    ratioPad2.Draw()                    #lower ratio
        mainPad.cd()
	if "pt" in obs.name:
	    mainPad.SetLogy(True)

	data.SetMarkerSize(1.1)

        gr.SetMarkerColor(0)
        gr.SetLineColor(0)
        gr.SetMarkerSize(0)

        gr_stat.SetMarkerSize(1.1)
        gr_stat.SetLineColor(0)

        gr_tot_ratio.SetMarkerColor(1)
        gr_tot_ratio.SetLineColor(1)
        gr_tot_ratio.SetMarkerSize(0)
    
        gr_stat_ratio.SetMarkerColor(1)
        gr_stat_ratio.SetLineColor(0)
	gr_stat_ratio.SetMarkerSize(0)

        gr_tot_ratio2.SetMarkerColor(1)
        gr_tot_ratio2.SetLineColor(1)
        gr_tot_ratio2.SetMarkerSize(0)
    
        gr_stat_ratio2.SetMarkerColor(1)
        gr_stat_ratio2.SetLineColor(0)
	gr_stat_ratio2.SetMarkerSize(0)

        gr_theory_ratio2.SetMarkerColor(1)
        gr_theory_ratio2.SetLineColor(0)
        gr_theory_ratio2.SetLineWidth(10)
	gr_theory_ratio2.SetMarkerSize(0)

        truth_nominal.SetMarkerSize(0) 
	truth_nominal.SetLineWidth(2)
	truth_nominal.SetLineColor(kRed)

        truth_PS.SetMarkerSize(0) 
	truth_PS.SetLineWidth(2)
	truth_PS.SetLineColor(kViolet)
        truth_PS.SetLineStyle(7)

        truth_nominal_LO = truth_nominal.Clone()
        truth_nominal_LO.Scale(1./1.44)
        truth_nominal_LO.SetLineStyle(5)

        legend = TLegend(0.60, 0.50, 0.85, 0.90)
        if normalise:
            legend = TLegend(0.53, 0.50, 0.85, 0.90)
        legend.SetFillColor(0)
        legend.SetLineColor(0)
        legend.SetTextSize(0.042)
        legend.AddEntry(data,   "#bf{Unfolded data}",           "P")
        if normalise:
	    legend.AddEntry(truth_nominal, "#bf{t#bar{t}#gamma+tW#gamma (MG5_aMC+Pythia8)}",           "L")
	    legend.AddEntry(truth_PS, "#bf{t#bar{t}#gamma+tW#gamma (MG5_aMC+Herwig7)}",           "L")  #John
#	    legend.AddEntry(theory_xsec_nlo, "#bf{Theory NLO}",           "ep")
#            legend.AddEntry(gr_stat,   "#bf{Stat.}",          "FE")
#            legend.AddEntry(gr,    "#bf{Stat #oplus Syst.}",   "FE")
        else:
	    legend.AddEntry(theory_xsec_nlo, "#bf{Theory NLO}",           "ep")
            legend.AddEntry(gr_stat,   "#bf{Stat.}",          "FE")
            legend.AddEntry(gr,    "#bf{Stat #oplus Syst.}",   "FE")

        gr_stat_ratio.GetXaxis().SetTitle(obs.latex_name_axis)
        gr_stat_ratio.GetXaxis().SetTitle(obs.latex_name_axis)
        gr_stat_ratio.GetYaxis().SetTitle(obs.cross_section_name)

        multi_graph_main.Draw("A E2 P")
	multi_graph_main.SetMinimum(0)
	if normalise:
	    if obs.name == "ph_pt":
		multi_graph_main.SetMaximum(2.0)
		multi_graph_main.SetMinimum(0.0001)
	    if obs.name == "ph_eta":
		multi_graph_main.SetMaximum(1.4)
	    if channel == "sinlepton" and obs.name == "dR_lep_ph":
		multi_graph_main.SetMaximum(0.9)
	    if channel == "dilepton" and obs.name == "dR_lep_ph":
		multi_graph_main.SetMaximum(1.8)
	    if channel == "dilepton" and obs.name == "dPhi_lep":
		multi_graph_main.SetMaximum(1.2)
	    if channel == "dilepton" and obs.name == "dEta_lep":
		multi_graph_main.SetMaximum(1.4)
		
	if not normalise:
		multi_graph_main.SetMaximum(100)
		if obs.name == "dR_lep_ph" and channel == "sinlepton": 
			multi_graph_main.SetMaximum(500)
		if obs.name == "dPhi_lep":
			multi_graph_main.SetMaximum(60)
        	if obs.name == "ph_pt":
			 multi_graph_main.SetMaximum(80)
			 multi_graph_main.SetMinimum(0.001)
	 		 if channel == "sinlepton":
				 multi_graph_main.SetMaximum(25)
		if obs.name == "ph_eta":
			multi_graph_main.SetMinimum(0.00)
			multi_graph_main.SetMaximum(60)
		if obs.name == "dR_lep_ph":
			multi_graph_main.SetMinimum(0.00)
			multi_graph_main.SetMaximum(80)
		if obs.name == "dEta_lep":
			multi_graph_main.SetMinimum(0.00)
			multi_graph_main.SetMaximum(50)
		if obs.name == "ph_eta" and channel == "sinlepton":
                	multi_graph_main.SetMinimum(0.0)
                	multi_graph_main.SetMaximum(800)

        multi_graph_main.GetXaxis().SetTitle(obs.latex_name_axis)
        multi_graph_main.GetXaxis().SetTitle(obs.latex_name_axis)
        multi_graph_main.GetYaxis().SetTitle(obs.cross_section_name)
        if normalise:
	    multi_graph_main.GetYaxis().SetTitleSize(0.06)
            multi_graph_main.GetYaxis().SetTitleOffset(1.1)
	    multi_graph_main.GetYaxis().SetLabelSize(0.065)
        else:
	    if (obs.name == "ph_pt"):
	        multi_graph_main.GetYaxis().SetTitleOffset(1.4)
	    else:
	        multi_graph_main.GetYaxis().SetTitleOffset(1.2)
	    multi_graph_main.GetYaxis().SetLabelSize(0.06)
	multi_graph_main.GetXaxis().SetLabelSize(0)
        if (obs.name == "ph_pt"): multi_graph_main.GetXaxis().SetLimits(20, 300)
	if (obs.name == "ph_eta"): multi_graph_main.GetXaxis().SetLimits(0, 2.37)
	if (obs.name == "dR_lep_ph"): multi_graph_main.GetXaxis().SetLimits(0.4, 5.0)
	if (obs.name == "dEta_lep"): multi_graph_main.GetXaxis().SetLimits(0, 5.0)
	if (obs.name == "dPhi_lep"): multi_graph_main.GetXaxis().SetLimits(0, 3.14)
        truth_nominal.SetLineStyle(1)
        theory_xsec_nlo.SetLineColor(kBlue)
        theory_xsec_nlo.SetMarkerColor(kBlue);
        theory_xsec_nlo.SetMarkerStyle(22);
        theory_xsec_nlo.SetMarkerSize(1.1);
        if normalise:
            truth_nominal.Draw("same A HIST ][")
#            truth_PS.Draw("same A HIST ][")
#        theory_xsec_nlo.Draw("same P")
	datacopy = data.Clone()
        for i in range(0,data.GetNbinsX()+1):
	    datacopy.SetBinError(i,0)
#################################################################
        # Draw ticks of axes (in main pad) over drawn histograms/error bars
        gPad.RedrawAxis("g")
#################################################################
        datacopy.Draw("same P")
        legend.Draw("same")

#        al.make_ATLAS_label( 0.19, 0.85,  1, c1, 0.05, "Internal", 2.2)
        al.make_ATLAS_label( 0.19, 0.85,  1, c1, 0.05, "Internal") 
#        al.make_ATLAS_label( 0.19, 0.85,  1, c1, 0.05, "Preliminary") 

        al.make_ATLAS_string( 0.19, 0.79, al.LUMI_STRING, 0.05)
    	if normalise:
    	    text_box = "Normalised cross-section"
    	else:
    	    text_box = "Absolute cross-section"
    	al.make_ATLAS_string( 0.19, 0.73, text_box, 0.05)    
        if channel == "sinlepton":
	   text_box = "Single lepton"
        else:
	   text_box = "e#mu"
    	al.make_ATLAS_string(0.19, 0.67, text_box, 0.05)    

	#gPad.RedrawAxis()
        gPad.Modified()
        gPad.Update()
        c1.Modified()
        c1.Update()

	ratioPad.cd()
	ratio_nominal = truth_nominal.Clone()
	ratio_nominal_LO = truth_nominal_LO.Clone()
	ratio_theory_xsec_nlo = hist_theory_xsec_nlo.Clone()
	ratio_PS = truth_PS.Clone()
	ratio_nominal.Divide(data)
	ratio_nominal_LO.Divide(data)
	ratio_theory_xsec_nlo.Divide(data)
	ratio_PS.Divide(data)
	multi_graph_ratio.Draw("A E2 P")
        if normalise:
            ratio_nominal.Draw("sameHIST ][")
#            ratio_PS.Draw("sameHIST ][")
#        ratio_theory_xsec_nlo.Draw("sameHIST ][")
####################################################
#	gPad.RedrawAxis()
##################################################

	multi_graph_ratio.GetXaxis().SetTitle(obs.latex_name_axis)       #upper ratio x-axis title
	multi_graph_ratio.GetYaxis().SetTitle("Pred./Data")
	if obs.name == "ph_pt": multi_graph_ratio.GetXaxis().SetLimits(20, 300)
	if obs.name == "ph_eta": multi_graph_ratio.GetXaxis().SetLimits(0, 2.37)
	if (obs.name == "dR_lep_ph"): multi_graph_ratio.GetXaxis().SetLimits(0.4, 5.0)
	if (obs.name == "dEta_lep"): multi_graph_ratio.GetXaxis().SetLimits(0, 5.0)
	if (obs.name == "dPhi_lep"): multi_graph_ratio.GetXaxis().SetLimits(0, 3.14)
	multi_graph_ratio.GetYaxis().SetRangeUser(0.7, 1.3)
	multi_graph_ratio.GetYaxis().SetNdivisions(005)
        multi_graph_ratio.GetXaxis().SetTickLength(0.08)

	multi_graph_ratio.GetYaxis().SetNdivisions(003)
#################################################################
        # Draw ticks of axes (in [1st] ratio pad for [normalised] absolute) over drawn histograms/error bars
        gPad.RedrawAxis("g")
#################################################################
        if not normalise: 
	    if obs.name == "ph_pt":
	  	    multi_graph_ratio.GetYaxis().SetRangeUser(0.7, 1.3)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name == "ph_eta":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.8, 1.2)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name ==  "dR_lep_ph" and channel == "dilepton":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.7, 1.3)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name ==  "dPhi_lep" and channel == "dilepton":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.8, 1.2)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name ==  "dEta_lep" and channel == "dilepton":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.8, 1.2)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
        else:
	    if obs.name == "ph_pt":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.75, 1.35)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name == "ph_eta":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.7, 1.3)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name ==  "dR_lep_ph" and channel == "dilepton":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.4, 1.5)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	    elif obs.name ==  "dPhi_lep" and channel == "dilepton":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.5, 1.5)
	    elif obs.name ==  "dEta_lep" and channel == "dilepton":
		    multi_graph_ratio.GetYaxis().SetRangeUser(0.7, 1.3)
                    multi_graph_ratio.GetXaxis().SetTickLength(0.08)
	multi_graph_ratio.GetYaxis().SetLabelFont(43) # Absolute font size in pixel (precision 3)
        multi_graph_ratio.GetYaxis().SetLabelSize(24)
        multi_graph_ratio.GetXaxis().SetLabelFont(43) # Absolute font size in pixel (precision 3)
        multi_graph_ratio.GetXaxis().SetLabelSize(24)
        if normalise:
	    multi_graph_ratio.GetYaxis().SetTitleSize(0.15)
            multi_graph_ratio.GetXaxis().SetTitleSize(0.14)
            multi_graph_ratio.GetXaxis().SetTitleOffset(1.1)
            multi_graph_ratio.GetYaxis().SetTitleOffset(0.4)
        else:
	    multi_graph_ratio.GetYaxis().SetTitleSize(0.13)
            multi_graph_ratio.GetXaxis().SetTitleSize(0.14)
            multi_graph_ratio.GetXaxis().SetTitleOffset(1.1)
            multi_graph_ratio.GetYaxis().SetTitleOffset(0.48)
        #remove label from 1st ratio only for normalized plots
        if normalise:
            multi_graph_ratio.GetXaxis().SetLabelSize(0)
        
        if normalise:
	    ratioPad2.cd()           #lower ratio
	ratio2_nominal = hist_theory_xsec_nlo.Clone()
	ratio2_PS = hist_theory_xsec_nlo.Clone()
        ratio2_PS.SetLineStyle(2)
	ratio2_nominal.Divide(truth_nominal)
	ratio2_PS.Divide(truth_PS)
        # set the color of the ratio histograms to
        # the color of histos in denominator
        ratio2_nominal.SetLineColor(kRed)
        ratio2_PS.SetLineColor(kViolet)

#*****************************************************************************************************
#   UNCOMMENT THIS **LINE** (AND THE NEXT **BLOCK**) TO ADD LOWER RATIO OF (ULTERNATIVE MCS AND DATA OVER NOMINAL MC) 
        if normalise:
#	    multi_graph_ratio2.Draw("A E2 P")
            ratio2_nominal.Draw("sameHIST ][")
#            ratio2_PS.Draw("sameHIST ][")
            if obs.name == "ph_pt":
                line = TLine(20,1,300,1)
            elif obs.name == "ph_eta":
                line = TLine(0,1,2.37,1)
            elif obs.name == "dR_lep_ph":
                line = TLine(0.4,1,5.0,1)
            elif obs.name == "dEta_lep":
                line = TLine(0,1,5.0,1)
            elif obs.name == "dPhi_lep":
                line = TLine(0,1,3.14,1)
            line.SetLineStyle(1)
            line.SetLineWidth(1)
            line.SetLineColor(kBlack)
            line.Draw("same")
###########################################
#	    gPad.RedrawAxis()
#############################################
#*****************************************************************************************************
#   UNCOMMENT THIS **BLOCK** TO ADD LOWER RATIO OF (ULTERNATIVE MCS AND DATA OVER NOMINAL MC) 
#+++++++++++++++++++++++++++++++++++++++++
        if normalise:
 	    ratio2_nominal.GetXaxis().SetTitle(obs.latex_name_axis)
	    ratio2_nominal.GetYaxis().SetTitle("Theory/MC")
            ratio2_nominal.GetXaxis().SetTickLength(0.08)
            ratio2_nominal.GetYaxis().SetNdivisions(003)

	    if obs.name == "ph_pt": ratio2_nominal.GetXaxis().SetLimits(20, 300)
	    if obs.name == "ph_eta": ratio2_nominal.GetXaxis().SetLimits(0, 2.37)
	    if (obs.name == "dR_lep_ph"): ratio2_nominal.GetXaxis().SetLimits(0.4, 5.0)
	    if (obs.name == "dEta_lep"): ratio2_nominal.GetXaxis().SetLimits(0, 5.0)
	    if (obs.name == "dPhi_lep"): ratio2_nominal.GetXaxis().SetLimits(0, 3.14)

	    if obs.name == "ph_pt":
	   	    ratio2_nominal.GetYaxis().SetRangeUser(0.95, 1.05)
	    if obs.name == "ph_eta" :
	   	    ratio2_nominal.GetYaxis().SetRangeUser(0.8, 1.3)
	    elif obs.name ==  "dR_lep_ph" and channel == "dilepton":
	   	    ratio2_nominal.GetYaxis().SetRangeUser(0.65, 1.7)
		    ratio2_nominal.GetYaxis().SetNdivisions(003, kFALSE)
	    if obs.name == "dEta_lep":
	   	    ratio2_nominal.GetYaxis().SetRangeUser(0.9, 1.2)
		    ratio2_nominal.GetYaxis().SetNdivisions(003, kFALSE)
	    elif obs.name ==  "dPhi_lep" and channel == "dilepton":
		    ratio2_nominal.GetYaxis().SetRangeUser(0.75, 1.35)
	    ratio2_nominal.GetYaxis().SetLabelFont(43) # Absolute font size in pixel (precision 3)
            ratio2_nominal.GetYaxis().SetLabelSize(24)
            ratio2_nominal.GetXaxis().SetLabelFont(43) # Absolute font size in pixel (precision 3)
            ratio2_nominal.GetXaxis().SetLabelSize(24)
            if normalise:
	        ratio2_nominal.GetYaxis().SetTitleSize(0.15)
                ratio2_nominal.GetXaxis().SetTitleSize(0.16)
                ratio2_nominal.GetXaxis().SetTitleOffset(1.15)
                ratio2_nominal.GetYaxis().SetTitleOffset(0.4)
            else:
	        ratio2_nominal.GetYaxis().SetTitleSize(0.13)
                ratio2_nominal.GetXaxis().SetTitleSize(0.16)
                ratio2_nominal.GetXaxis().SetTitleOffset(1.15)
                ratio2_nominal.GetYaxis().SetTitleOffset(0.45)
#*********************************************************************************************************
	gPad.RedrawAxis()
	gPad.Modified()
	gPad.Update()
	c1.Modified()
	c1.Update()
	plot_name = ""
	if normalise:
		plot_name = "nomalised_"
        c1.SaveAs("./Results_Step3/unfolded_"+plot_name+obs.name+"_"+channel+"_"+str(n_iter)+"itr.pdf")
        c1.SaveAs("./Results_Step3/unfolded_"+plot_name+obs.name+"_"+channel+"_"+str(n_iter)+"itr.eps")
        c1.SaveAs("./Results_Step3/unfolded_"+plot_name+obs.name+"_"+channel+"_"+str(n_iter)+"itr.C")
