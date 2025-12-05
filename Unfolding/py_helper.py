import string
import random

def run_number_tree_13(name):

    """ Function to get run number from DESY file name """

    print name
    string = str(name)

    if "data" in string:
        return "data"
    else:
        index1 = string.find(".root")
        run_number = string[index1-6:index1]

        if "a.root" in name:
            run_number =  string[index1-7:index1]

        return run_number

def get_histogram_from_tree_mc15(file_list, region, histogram, channel, syst_type, data_lumi, run, dc14 = False, BDT_Scale = 1., debug = True, syst_branches = 0):

    """ Function to extract a histogram from a TTree, scale it to some luminosity, and then return it """
    
    from ROOT import TFile, TH1D, TH1, gROOT
    from array import array
    TH1.SetDefaultSumw2()

    blank_hist = TH1D()

    if (debug):
        print " "
        print "-------------------------- New Hist --------------------------"
        print "get_histogram_from_tree: File DSID  = ",file_list[0]
        print "get_histogram_from_tree: Selection  = ",region
        print "get_histogram_from_tree: Channel    = ",channel
        print "get_histogram_from_tree: Sample     = ",run
        print "get_histogram_from_tree: Systematic = ",syst_type
        print "get_histogram_from_tree: Histogram  = ",histogram
        print "get_histogram_from_tree: Luminosity = ",data_lumi

    
    hist_file = TFile(file_list[0],"READ")
    if not hist_file.IsOpen():
        print "FILE NOT FOUND: ",str(file_list[0])
        return blank_hist

    gROOT.cd()

    tree_name = "nominal"
    if not syst_type == "central" and not run == "data" and syst_branches == 0:
        tree_name = syst_type
    
    tree = hist_file.Get(tree_name)
    
    #define systematic if branch
    btagSF       = "weight_bTagSF_77"
#    leptonSF     = "weight_indiv_SF_MU_ID*weight_indiv_SF_MU_Isol*weight_indiv_SF_EL_Isol*weight_indiv_SF_EL_ID*weight_indiv_SF_EL_Reco*d_trig_SF"
    leptonSF     = "weight_leptonSF"
    weightPileup = "weight_pileup"

    #weightPileup = "1."
    #leptonSF     = "1."
    #btagSF       = "1."

    if syst_branches == 1:
        leptonSF = syst_type
    elif syst_branches == 2:
        btagSF = syst_type
    
    ###-- This is one of the things that is returned to the user --###
    number_of_events    = 0
    acceptance          = 0.
    acceptance_scale    = 1.
    entries_with_pileup = 0.
    no_weight_integral  = 1.

    if not run == "data":

        ###-- Caculate the number of events from sumWeights tree --###
        nev = hist_file.Get("sumWeights")
        sum_weights = 0
        for i in nev:
            sum_weights = sum_weights + i.totalEventsWeighted
        number_of_events = sum_weights
        
        if number_of_events == 0:
            print "Warning, no entries in this file"

        weight_string_without_pileup    = "weight_mc*"                     + leptonSF + "*" + btagSF + "*("
        weight_string_with_pileup       = "weight_mc*" +weightPileup + "*" + leptonSF + "*" + btagSF + "*("
            
        hist_weights = TH1D("hist1"+id_generator(),"", 1, 0., 100.)
        tree.Project(hist_weights.GetName(), "mu", weight_string_with_pileup + channel[1] + region[1] + ")")  ## You comemnted this out sicne it's not needed

        ###-- Calculate the acceptance --###
        entries_with_pileup = hist_weights.GetEntries()
        weight_with_pileup  = hist_weights.Integral()

        if (debug):
            print "Projecting histogram without pileup weights"

        tree.Project(hist_weights.GetName(), "mu", weight_string_without_pileup + channel[1] + region[1] + ")")

        entries_without_pileup = hist_weights.GetEntries()
        weight_without_pileup = hist_weights.Integral()

        if not entries_without_pileup == 0:
            acceptance_scale = entries_with_pileup / entries_without_pileup
            
        if not number_of_events == 0:
            acceptance = entries_without_pileup / float(number_of_events)
            #print "Acceptance = ",acceptance
            #acceptance = (1./acceptance_scale)*(entries_with_pileup / float(number_of_events)) ##you were doing this, but it makes no sense. So you commented it out and remove all the stuff that isn't actually needed in this function to save time using the project command.
            #print "And now = ",acceptance
            #acceptance = entries_with_pileup / float(number_of_events)

    gROOT.cd()
    
    ### Project the histogram from the tree unless it's the modelling plots ###
    hist_name = run+"_"+id_generator()

    return_hist = TH1D()

    if (debug):
        print "get_histogram_from_tree: File       = ",hist_file
        print "get_histogram_from_tree: Tree       = ",tree

    if histogram[5] == -1:
        return_hist = TH1D(hist_name, histogram[1], len(histogram[6])-1, array('d',histogram[6]))
    else:
        return_hist = TH1D(hist_name, histogram[1], histogram[5], histogram[6], histogram[7])

    weight_string = "weight_mc*" + weightPileup + "*" + leptonSF + "*" + btagSF + "*("

    if (debug):
        print "get_histogram_from_tree: Weights    = ",weight_string

    if run == "data":   
        weight_string = "("     
        tree.Project(hist_name, histogram[0],  "(" + channel[1] + region[1] + ")")
    else:
        tree.Project(hist_name, histogram[0],  weight_string + channel[1] + region[1] + ")")

    if (debug):
        print "get_histogram_from_tree: Entries    = ",return_hist.GetEntries()
        print "get_histogram_from_tree: Integral   = ",return_hist.Integral()
        print "get_histogram_from_tree: Projection = ",weight_string + channel[1] + region[1] + ")"
    

    ### Make the overflow bin the last bin in the histogram ###  
    if return_hist.GetBinContent(return_hist.GetNbinsX()+1) !=0:
        return_hist.SetBinContent(return_hist.GetNbinsX(),return_hist.GetBinContent(return_hist.GetNbinsX()) + return_hist.GetBinContent(return_hist.GetNbinsX()+1))
        return_hist.SetBinError(return_hist.GetNbinsX(), ((return_hist.GetBinError(return_hist.GetNbinsX())**2) + (return_hist.GetBinError(return_hist.GetNbinsX()+1)**2))**0.5)

    ###if not run == "data":
        ###print "return_hist.Integral() = ",return_hist.Integral()
        ###print "weight without pileup  = ",weight_without_pileup 
        ###print "division = ",1./(return_hist.Integral() / weight_without_pileup)
        #acceptance = acceptance / (return_hist.Integral() / weight_without_pileup )
        
    return_hist = return_hist.Clone(hist_name+"_clone")
    
    if run == "data":
        return [return_hist, 1.0, 1.0]
    else:
        try:
            cross_section = file_list[1]
            k_factor      = file_list[2]
            effective_luminosity = number_of_events / float(cross_section * k_factor)
            return_hist.Scale(data_lumi/effective_luminosity)
            
            ###-- Now correct for the empty pileup weights --###
            #return_hist.Scale(1./acceptance_scale)

            if (debug):
                print "get_histogram_from_tree: Acceptance       = ",acceptance
                print "get_histogram_from_tree: Acceptance Scale = ",acceptance_scale
                print "get_histogram_from_tree: Entries          = ",return_hist.GetEntries()
                print "get_histogram_from_tree: Integral         = ",return_hist.Integral()
            return [return_hist, number_of_events, acceptance]
        except:
            return [blank_hist, number_of_events, acceptance]

        #if not "data" in run:
        #return_hist.Scale(2)
        #return return_hist

def remove_negative_entries(hist):

    """ Set all negative entries to zero """
    for bin in range(0, hist.GetNbinsX()):
        if hist.GetBinContent(bin) < 0.:
            hist.SetBinContent(bin, 0.)
            hist.SetBinError(bin, 0.)

def sum_overflow(hist):
    """ Add all overflow entries to the histogram """

    if hist.GetBinContent(hist.GetNbinsX()+1) !=0:
        hist.SetBinContent(hist.GetNbinsX(),hist.GetBinContent(hist.GetNbinsX()) + hist.GetBinContent(hist.GetNbinsX()+1))
        hist.SetBinError(hist.GetNbinsX(), ((hist.GetBinError(hist.GetNbinsX())**2) + (hist.GetBinError(hist.GetNbinsX()+1)**2))**0.5)
    return hist


def divide_by_bin_width(histogram, factor):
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

def id_generator(size=6, chars=string.ascii_uppercase + string.digits):
    """ Function to return random string of letters and numbers
    the range may be specified by the first argument """

    return ''.join(random.choice(chars) for x in range(size))

def getDiffPlot(hist1, hist2, basehist, variation):

    """ Function to apply the difference between hist1 and hist2 to the base hist
        variation = 1 (sigma up)
        variation = 2 (sigma down) """

    from ROOT import TH1
    TH1.SetDefaultSumw2()

    hist_a = hist1.Clone()
    hist_b = hist2.Clone()

    hist_a.Add(hist_b, -1)

    basehist.Add(hist_a, variation)

    return basehist

def getScaledErrors(hist):

    """ Function to return the scaled entries of a histogram """

    from ROOT import TH1, TH1D, TH1F
    import math
    TH1.SetDefaultSumw2()

    scaled_error = 0;
    number = hist.GetNbinsX()
    i = 0
    while i <= number:

        scaled_error += pow(hist.GetBinError(i),2)
        i = i + 1

#    if scaled_error==0: print "WARNING no error in histogram ",hist
    return math.sqrt(scaled_error)

def text_output(hist):

    """ Spits out a string line to go in the txt files for Yvonnes fitter """

    from ROOT import TH1
    TH1.SetDefaultSumw2()

    output_string = "0 "+str(hist.Integral())+" "+str(getScaledErrors(hist))+" 1.0 0.0 1.0 0.0"

    return str(output_string)

def run_number_tree(name):

    """ Function to get run number from DESY file name """

    string = str(name)

    if "data" in string:
        return "data"
    else:
        index1 = string.find("/1")
        if "200" in string:
            index1 = string.find("/2")
        run_number = string[index1+1:index1+7]
        return run_number
    
def run_number(name):

    """ Function to get run number from file name """

    string = str(name)

    index1 = string.find("DileptonCycle.")
#    index2 = string.find(".MC")

    run_number = string[index1+14:index1+20]

    return run_number



def get_fake_histogram_from_tree_mc15(file_list, region, histogram, channel, syst_type, data_lumi, run, dc14 = False, BDT_Scale = 1., debug = True):

    """ Function to extract a histogram from a TTree, scale it to some luminosity, and then return it """
    
    from ROOT import TFile, TH1D, TH1, gROOT
    from array import array
    TH1.SetDefaultSumw2()

    blank_hist = TH1D()

    if (debug):
        print " "
        print "-------------------------- New Hist --------------------------"
        print "get_histogram_from_tree: File DSID  = ",file_list[0]
        print "get_histogram_from_tree: Selection  = ",region
        print "get_histogram_from_tree: Channel    = ",channel
        print "get_histogram_from_tree: Sample     = ",run
        print "get_histogram_from_tree: Systematic = ",syst_type
        print "get_histogram_from_tree: Histogram  = ",histogram
        print "get_histogram_from_tree: Luminosity = ",data_lumi

    
    hist_file = TFile(file_list[0],"READ")
    if not hist_file.IsOpen():
        print "FILE NOT FOUND: ",str(file_list[0])
        return blank_hist

    gROOT.cd()

    if not dc14:
        tree = hist_file.Get("mini_use")
        if run == "data":
            tree = hist_file.Get("mini_use")
    else:
        tree = hist_file.Get("nominal")

    ###-- This is one of the things that is returned to the user --###
    number_of_events = 0

    if not dc14:
        if not run == "data" and run == "105200":
            nev = hist_file.Get("mini_cutflow_ee")
            number_of_events = nev.GetBinContent(1)
        if not run == "data" and run == "110404":
            number_of_events = 4.990000000000e+07
        elif not run == "data":
            nev = hist_file.Get("mini_cutflow_ee")
            number_of_events = nev.GetBinContent(1)
        if run == "105200":
            number_of_events = 11000000
    else:
        if not run == "data":
            nev = hist_file.Get("sumWeights")
            sum_weights = 0
            for i in nev:
                sum_weights = sum_weights + i.totalEventsWeighted
            number_of_events = sum_weights
            print number_of_events
            
    gROOT.cd()
    
    ### Project the histogram from the tree unless it's the modelling plots ###
    hist_name = run+"_"+id_generator()

    return_hist = TH1D()

    if (debug):
        print "get_histogram_from_tree: File       = ",hist_file
        print "get_histogram_from_tree: Tree       = ",tree

    if histogram[5] == -1:
        return_hist = TH1D(hist_name, histogram[1], len(histogram[6])-1, array('d',histogram[6]))
    else:
        return_hist = TH1D(hist_name, histogram[1], histogram[5], histogram[6], histogram[7])

    #weight_string = "weight_mc*weight_pileup*weight_leptonSF*weight_bTagSF*("
    weight_string = "weight_mc*("

    if (debug):
        print "get_histogram_from_tree: Weights    = ",weight_string

    fake_string = " && ((!(d_lep_truth_type[0] == 2 || d_lep_truth_type[0] == 6)) || (!(d_lep_truth_type[1] == 2 || d_lep_truth_type[1] == 6)))"
    fake_string = " && ((d_lep_truth_type[0] != 2 && d_lep_truth_type[0] != 6) || (d_lep_truth_type[1] != 2 && d_lep_truth_type[1] !=6))"

    fake_string = " && ((d_lep_truth_type[0] != 2 && d_lep_truth_type[1] != 2) || (d_lep_truth_type[0] != 6 && d_lep_truth_type[1] != 6))"

    fake_string = " && (((d_lep_truth_type[0] != 2 || d_lep_truth_type[1] !=2) && (d_lep_type[0]==11 && d_lep_type[1]==11)) || ((d_lep_truth_type[0] != 6 || d_lep_truth_type[1] !=6) && (d_lep_type[0]==13 && d_lep_type[1]==13)))"
    
    if run == "data":        
        tree.Project(hist_name, histogram[0],  "(" + channel[1] + region[1] + ")")
    else:
        tree.Project(hist_name, histogram[0],  weight_string + channel[1] + region[1] + fake_string +")")

    if (debug):
        print "get_histogram_from_tree: Entries    = ",return_hist.GetEntries()
        print "get_histogram_from_tree: Integral   = ",return_hist.Integral()
        print "get_histogram_from_tree: Projection = ",weight_string + channel[1] + region[1] + ")"
    
    ### Make the overflow bin the last bin in the histogram ###  
    if return_hist.GetBinContent(return_hist.GetNbinsX()+1) !=0:
        return_hist.SetBinContent(return_hist.GetNbinsX(),return_hist.GetBinContent(return_hist.GetNbinsX()) + return_hist.GetBinContent(return_hist.GetNbinsX()+1))
        return_hist.SetBinError(return_hist.GetNbinsX(), ((return_hist.GetBinError(return_hist.GetNbinsX())**2) + (return_hist.GetBinError(return_hist.GetNbinsX()+1)**2))**0.5)
        
    return_hist = return_hist.Clone(hist_name+"_clone")
    
    if run == "data":
        return [return_hist, 1.0]
    else:
        try:
            return_hist.Scale(BDT_Scale* data_lumi/(number_of_events/(file_list[1]*file_list[2])))# 2* is for abby's splitting
            if (debug):
                print "get_histogram_from_tree: Entries*   = ",return_hist.GetEntries()
                print "get_histogram_from_tree: Integral*  = ",return_hist.Integral()
            return [return_hist, number_of_events]
        except:
            return [blank_hist, number_of_events]

        #if not "data" in run:
        #return_hist.Scale(2)
        #return return_hist        

def get_mlb_histogram_from_tree_mc15(file_list, region, histogram, channel, syst_type, data_lumi, run, dc14 = False, BDT_Scale = 1., debug = True, reject_fakes = True):

    """ Function to extract a histogram from a TTree, scale it to some luminosity, and then return it """
    
    from ROOT import TFile, TH1D, TH1, gROOT, TLorentzVector
    from array import array
    TH1.SetDefaultSumw2()

    blank_hist = TH1D()

    if (debug):
        print " "
        print "-------------------------- New Hist --------------------------"
        print "get_histogram_from_tree: File DSID  = ",file_list[0]
        print "get_histogram_from_tree: Selection  = ",region
        print "get_histogram_from_tree: Channel    = ",channel
        print "get_histogram_from_tree: Sample     = ",run
        print "get_histogram_from_tree: Systematic = ",syst_type
        print "get_histogram_from_tree: Histogram  = ",histogram
        print "get_histogram_from_tree: Luminosity = ",data_lumi

    
    hist_file = TFile(file_list[0],"READ")
    if not hist_file.IsOpen():
        print "FILE NOT FOUND: ",str(file_list[0])
        return blank_hist

    gROOT.cd()

    tree = hist_file.Get("nominal")

    ###-- This is one of the things that is returned to the user --###
    number_of_events = 0

    if not run == "data":
        nev = hist_file.Get("sumWeights")
        sum_weights = 0
        for i in nev:
            sum_weights = sum_weights + i.totalEventsWeighted
        number_of_events = sum_weights
        print number_of_events
            
    gROOT.cd()
    
    ### Project the histogram from the tree unless it's the modelling plots ###
    hist_name = run+"_"+id_generator()

    return_hist = TH1D()

    if (debug):
        print "get_histogram_from_tree: File       = ",hist_file
        print "get_histogram_from_tree: Tree       = ",tree

    if histogram[5] == -1:
        return_hist = TH1D(hist_name, histogram[1], len(histogram[6])-1, array('d',histogram[6]))
    else:
        return_hist = TH1D(hist_name, histogram[1], histogram[5], histogram[6], histogram[7])



    for entry in tree:
        if entry.d_lep_n < 2:
            continue
        if entry.d_bjet_n < 1:
            continue
        if entry.d_jet_n < 2:
            continue
        if (entry.d_lep_charge[0] * entry.d_lep_charge[1]) >= 0:
            continue
        if not (entry.d_lep_iso_gradient[0] or not entry.d_lep_iso_gradient[1]):
            continue
        if not ((entry.d_lep_type[0]==11 and entry.d_lep_type[1]==11) or ((entry.d_lep_type[0]==13 and entry.d_lep_type[1]==13))):
            continue
        if (entry.d_lep_type[0] == 11 and entry.d_lep_type[1] == 11):
            if not entry.d_trig_e17:
                continue
            if not ("data" in run):
                if reject_fakes and not ("data" in run):
                    if not (entry.d_lep_truth_type[0] == 2 and entry.d_lep_truth_type[1] == 2): #reject fakes
                        continue
                else:
                    if entry.d_lep_truth_type[0] == 2 and entry.d_lep_truth_type[1] == 2:
                        continue
                
        elif (entry.d_lep_type[0] == 13 and entry.d_lep_type[1] == 13):
            if not entry.d_trig_mu14:
                continue
            if not ("data" in run):
                if reject_fakes:
                    if not (entry.d_lep_truth_type[0] == 6 and entry.d_lep_truth_type[1] == 6): #reject fakes
                        continue
                else:
                    if entry.d_lep_truth_type[0] == 6 and entry.d_lep_truth_type[1] == 6:
                        continue
                
            
        else:
            print "You shouldn't be here!"
            continue
        if not (entry.d_met_et > 30):
            continue
        if not (abs(entry.d_dilep_m - 91) > 10 and abs(entry.d_dilep_m) > 15):
            continue

        if debug:
            print " "
            print "passed all selections: "
            print " d_lep_type[0]",entry.d_lep_type[0]
            print " d_lep_type[1]",entry.d_lep_type[1]
            print " met",entry.d_met_et
            print " M",entry.d_dilep_m
        
        lepton1  = TLorentzVector()
        lepton2  = TLorentzVector()
        jet1     = TLorentzVector()
        jet2     = TLorentzVector()
        jet1_set = False
        jet2_set = False

        lepton1.SetPtEtaPhiE(entry.d_lep_pt[0], entry.d_lep_eta[0], entry.d_lep_phi[0], entry.d_lep_e[0])
        lepton2.SetPtEtaPhiE(entry.d_lep_pt[1], entry.d_lep_eta[1], entry.d_lep_phi[1], entry.d_lep_e[1])
        
        bjet_index = []
        jet_index  = []
        for i in range(0, len(entry.jet_pt)):
            if entry.jet_mv2c20[i] > -0.3867:
                bjet_index.append(i)
            else:
                jet_index.append(i)

        if debug:
            print "Bjets identified",bjet_index
            print "Jets  identified",jet_index
        
        if len(bjet_index) > 0:
            #print "Setting Jet 1, bjet"
            jet1.SetPtEtaPhiE(entry.jet_pt[bjet_index[0]]/1000., entry.jet_eta[bjet_index[0]], entry.jet_phi[bjet_index[0]], entry.jet_e[bjet_index[0]]/1000.)
            jet1_set = True
            #print "Done Setting Jet 1"
        if len(bjet_index) > 1:
            #print "Setting Jet 2, bjet"
            jet2.SetPtEtaPhiE(entry.jet_pt[bjet_index[1]]/1000., entry.jet_eta[bjet_index[1]], entry.jet_phi[bjet_index[1]], entry.jet_e[bjet_index[1]]/1000.)
            jet2_set = True
            #print "Done Setting Jet 2"
            
        if not jet1_set:
            print "FUUUUUUUCK Shouldn't see this!"
            jet1.SetPtEtaPhiE(entry.d_jet_pt[jet_index[0]], entry.d_jet_eta[jet_index[0]], entry.d_jet_phi[jet_index[0]], entry.d_jet_e[jet_index[0]])
            jet1_set = True
            #print "done"
        if not jet2_set:
            #print "Setting jet2, non bjet"
            jet2.SetPtEtaPhiE(entry.jet_pt[jet_index[0]]/1000., entry.jet_eta[jet_index[0]], entry.jet_phi[jet_index[0]], entry.jet_e[jet_index[0]]/1000.)
            jet2_set = True
            #print "Done Setting Jet 2"

        l1j1 = lepton1 + jet1
        l1j2 = lepton1 + jet2
        l2j1 = lepton2 + jet1
        l2j2 = lepton2 + jet2

        av_mlb_1 = 0.5*(l1j1.M() + l2j2.M())
        av_mlb_2 = 0.5*(l1j2.M() + l2j1.M())

        fill_weight = 1.
        if not run == "data":
            fill_weight = entry.weight_mc
            
        if av_mlb_1 < av_mlb_2:
            return_hist.Fill(av_mlb_1, fill_weight)
        else:
            return_hist.Fill(av_mlb_2, fill_weight)
            
    if (debug):
        print "get_histogram_from_tree: Entries    = ",return_hist.GetEntries()
        print "get_histogram_from_tree: Integral   = ",return_hist.Integral()
        print "get_histogram_from_tree: Projection = ",weight_string + channel[1] + region[1] + ")"
    
    ### Make the overflow bin the last bin in the histogram ###  
    if return_hist.GetBinContent(return_hist.GetNbinsX()+1) !=0:
        return_hist.SetBinContent(return_hist.GetNbinsX(),return_hist.GetBinContent(return_hist.GetNbinsX()) + return_hist.GetBinContent(return_hist.GetNbinsX()+1))
        return_hist.SetBinError(return_hist.GetNbinsX(), ((return_hist.GetBinError(return_hist.GetNbinsX())**2) + (return_hist.GetBinError(return_hist.GetNbinsX()+1)**2))**0.5)
        
    return_hist = return_hist.Clone(hist_name+"_clone")
    
    if run == "data":
        return [return_hist, 1.0]
    else:
        try:
            return_hist.Scale(BDT_Scale* data_lumi/(number_of_events/(file_list[1]*file_list[2])))# 2* is for abby's splitting
            if (debug):
                print "get_histogram_from_tree: Entries*   = ",return_hist.GetEntries()
                print "get_histogram_from_tree: Integral*  = ",return_hist.Integral()
            return [return_hist, number_of_events]
        except:
            return [blank_hist, number_of_events]

        #if not "data" in run:
        #return_hist.Scale(2)
        #return return_hist        


def get_bjet_pt_histogram_from_tree_mc15(file_list, region, histogram, channel, syst_type, data_lumi, run, dc14 = False, BDT_Scale = 1., debug = True, reject_fakes = True):

    """ Function to extract a histogram from a TTree, scale it to some luminosity, and then return it """
    
    from ROOT import TFile, TH1D, TH1, gROOT, TLorentzVector
    from array import array
    TH1.SetDefaultSumw2()

    blank_hist = TH1D()

    if (debug):
        print " "
        print "-------------------------- New Hist --------------------------"
        print "get_histogram_from_tree: File DSID  = ",file_list[0]
        print "get_histogram_from_tree: Selection  = ",region
        print "get_histogram_from_tree: Channel    = ",channel
        print "get_histogram_from_tree: Sample     = ",run
        print "get_histogram_from_tree: Systematic = ",syst_type
        print "get_histogram_from_tree: Histogram  = ",histogram
        print "get_histogram_from_tree: Luminosity = ",data_lumi

    
    hist_file = TFile(file_list[0],"READ")
    if not hist_file.IsOpen():
        print "FILE NOT FOUND: ",str(file_list[0])
        return blank_hist

    gROOT.cd()

    tree = hist_file.Get("nominal")

    ###-- This is one of the things that is returned to the user --###
    number_of_events = 0

    if not run == "data":
        nev = hist_file.Get("sumWeights")
        sum_weights = 0
        for i in nev:
            sum_weights = sum_weights + i.totalEventsWeighted
        number_of_events = sum_weights
        print number_of_events
            
    gROOT.cd()
    
    ### Project the histogram from the tree unless it's the modelling plots ###
    hist_name = run+"_"+id_generator()

    return_hist = TH1D()

    if (debug):
        print "get_histogram_from_tree: File       = ",hist_file
        print "get_histogram_from_tree: Tree       = ",tree

    if histogram[5] == -1:
        return_hist = TH1D(hist_name, histogram[1], len(histogram[6])-1, array('d',histogram[6]))
    else:
        return_hist = TH1D(hist_name, histogram[1], histogram[5], histogram[6], histogram[7])

    if (debug):
        print "get_histogram_from_tree: Weights    = ",weight_string

    for entry in tree:
        if entry.d_lep_n < 2:
            continue
        if entry.d_bjet_n < 1:
            continue
        if entry.d_jet_n < 2:
            continue
        if (entry.d_lep_charge[0] * entry.d_lep_charge[1]) >= 0:
            continue
        if not (entry.d_lep_iso_gradient[0] or not entry.d_lep_iso_gradient[1]):
            continue
        if not ((entry.d_lep_type[0]==11 and entry.d_lep_type[1]==11) or ((entry.d_lep_type[0]==13 and entry.d_lep_type[1]==13))):
            continue
        if (entry.d_lep_type[0] == 11 and entry.d_lep_type[1] == 11):
            if not entry.d_trig_e17:
                continue
            if not ("data" in run):
                if reject_fakes and not ("data" in run):
                    if not (entry.d_lep_truth_type[0] == 2 and entry.d_lep_truth_type[1] == 2): #reject fakes
                        continue
                else:
                    if entry.d_lep_truth_type[0] == 2 and entry.d_lep_truth_type[1] == 2:
                        continue
                
        elif (entry.d_lep_type[0] == 13 and entry.d_lep_type[1] == 13):
            if not entry.d_trig_mu14:
                continue
            if not ("data" in run):
                if reject_fakes:
                    if not (entry.d_lep_truth_type[0] == 6 and entry.d_lep_truth_type[1] == 6): #reject fakes
                        continue
                else:
                    if entry.d_lep_truth_type[0] == 6 and entry.d_lep_truth_type[1] == 6:
                        continue
        else:
            print "You shouldn't be here!"
            continue
        if not (entry.d_met_et > 30):
            continue
        if not (abs(entry.d_dilep_m - 91) > 10 and abs(entry.d_dilep_m) > 15):
            continue


        
        if debug:
            print " "
            print "passed all selections: "
            print " d_lep_type[0]",entry.d_lep_type[0]
            print " d_lep_type[1]",entry.d_lep_type[1]
            print " met",entry.d_met_et
            print " M",entry.d_dilep_m

        fill_weight = 1.
        if not run == "data":
            fill_weight = entry.weight_mc        
        
        for i in range(0, len(entry.jet_pt)):
            if entry.jet_mv2c20[i] > -0.3867:
                return_hist.Fill(entry.jet_pt[i]/1000., fill_weight)        
            
    if (debug):
        print "get_histogram_from_tree: Entries    = ",return_hist.GetEntries()
        print "get_histogram_from_tree: Integral   = ",return_hist.Integral()
        print "get_histogram_from_tree: Projection = ",weight_string + channel[1] + region[1] + ")"
    
    ### Make the overflow bin the last bin in the histogram ###  
    if return_hist.GetBinContent(return_hist.GetNbinsX()+1) !=0:
        return_hist.SetBinContent(return_hist.GetNbinsX(),return_hist.GetBinContent(return_hist.GetNbinsX()) + return_hist.GetBinContent(return_hist.GetNbinsX()+1))
        return_hist.SetBinError(return_hist.GetNbinsX(), ((return_hist.GetBinError(return_hist.GetNbinsX())**2) + (return_hist.GetBinError(return_hist.GetNbinsX()+1)**2))**0.5)
        
    return_hist = return_hist.Clone(hist_name+"_clone")
    
    if run == "data":
        return [return_hist, 1.0]
    else:
        try:
            return_hist.Scale(BDT_Scale* data_lumi/(number_of_events/(file_list[1]*file_list[2])))# 2* is for abby's splitting
            if (debug):
                print "get_histogram_from_tree: Entries*   = ",return_hist.GetEntries()
                print "get_histogram_from_tree: Integral*  = ",return_hist.Integral()
            return [return_hist, number_of_events]
        except:
            return [blank_hist, number_of_events]

        #if not "data" in run:
        #return_hist.Scale(2)
        #return return_hist        

def get_fake_histogram_from_tree(file_list, region, histogram, channel, syst_type, data_lumi, run):

    """ Function to extract a histogram from a TTree, scale it to some luminosity, and then return it """
    
    from ROOT import TFile, TH1D, TH1, gROOT
    from array import array
    TH1.SetDefaultSumw2()

    blank_hist = TH1D()

    debug = False
    
    hist_file = TFile(file_list[0],"READ")
    if not hist_file.IsOpen():
        print "FILE NOT FOUND: ",str(file_list[0])
        return blank_hist

    gROOT.cd()
    tree = hist_file.Get("mini_use")
    if run == "data":
        tree = hist_file.Get("mini_use")
    
    number_of_events = 0
    
    gROOT.cd()
    
    ### Project the histogram from the tree unless it's the modelling plots ###
    hist_name_ss = str(histogram[0])+"_"+str(region[0])+"_fake_ss_"+str(channel[0])+"_"+str(syst_type)+id_generator()
    hist_name_os = str(histogram[0])+"_"+str(region[0])+"_fake_os_"+str(channel[0])+"_"+str(syst_type)+id_generator()

    hist_ss = TH1D()
    hist_os = TH1D()

    if (debug):
        print " " 
        print "run          ",run
        print "region       ",region
        print "histogram    ",histogram
        print "channel      ",channel
        print "syst_type    ",syst_type
        print "data_lumi    ",data_lumi
        print "file_list[0] ",file_list[0]
        print "File = ",hist_file
        print "Tree = ",tree
        
    if histogram[5] == -1:
        hist_ss = TH1D(hist_name_ss, histogram[1], len(histogram[6])-1, array('d',histogram[6]))
        hist_os = TH1D(hist_name_os, histogram[1], len(histogram[6])-1, array('d',histogram[6]))
    else:
        hist_ss = TH1D(hist_name_ss, histogram[1], histogram[5], histogram[6], histogram[7])
        hist_os = TH1D(hist_name_os, histogram[1], histogram[5], histogram[6], histogram[7])

    region_os = region[1]
    region_ss = region[1]
    if region[2] == "signal":
        region_ss = "(lep_pt[0] > 25000 && lep_pt[1] > 25000) && ((flag_DL & 0x3bfff)  == 0x3bfff)"
    if region[2] == "richard":
        region_ss = "(lep_pt[0] > 25000 && lep_pt[1] > 25000) && ((flag_DL & 0x627ff)  == 0x627ff)"
    if region[2] == "bdt":
        region_ss = "(lep_pt[0] > 25000 && lep_pt[1] > 25000) && BDTclassifier > 0.3 && ((flag_DL & 0x623ff)  == 0x623ff)"

    print " "
    print "FAKES"
    print "Region SS = ",region_ss
    print "Region OS = ",region_os
        
    tree.Project(hist_name_ss, histogram[0],  "(" + region_ss + channel[1] + ")")
    tree.Project(hist_name_os, histogram[0],  "(" + region_os + channel[1] + ")")
    
    print "Hist SS = ",hist_ss.GetEntries()
    print "Hist OS = ",hist_os.GetEntries()

    ### Make the overflow bin the last bin in the histogram ###  
    if hist_ss.GetBinContent(hist_ss.GetNbinsX()+1) !=0:
        hist_ss.SetBinContent(hist_ss.GetNbinsX(),hist_ss.GetBinContent(hist_ss.GetNbinsX()) + hist_ss.GetBinContent(hist_ss.GetNbinsX()+1))
    if hist_os.GetBinContent(hist_os.GetNbinsX()+1) !=0:
        hist_os.SetBinContent(hist_os.GetNbinsX(),hist_os.GetBinContent(hist_os.GetNbinsX()) + hist_os.GetBinContent(hist_os.GetNbinsX()+1))

    print "Hist SS = ",hist_ss.GetEntries()
    print "Hist OS = ",hist_os.GetEntries()
    
    hist_ss.Add(hist_os, -1)
    print "Hist SS = ",hist_ss.GetEntries()

    hist_ss = hist_ss.Clone(hist_name_ss+"_clone")
    
    return hist_ss
    



def get_histogram(file, histname):

    from ROOT import TFile, TH1D, TH1
    TH1.SetDefaultSumw2()

    hist = TH1D()
    hist = file.Get(histname)

    return hist

def get_histogram(file, histname):

    from ROOT import TFile, TH1D, TH1
    TH1.SetDefaultSumw2()

    hist = TH1D()
    hist = file.Get(histname)

    return hist

def get_file(filename):

    from ROOT import TFile

    file = TFile(filename,"READ")

    return file

def get_histogram_from_file(filename, histname):

    from ROOT import TFile, TH1D, TH1

    TH1.SetDefaultSumw2()

    fileA = TFile(filename,"READ")
    hist = fileA.Get(histname)

#    if file.IsOpen():
#        hist = file.Get(histname)
#        file.ls()
#    else:
#        print "Could Not Open ",filename

#    try:
#        if hist.GetEntries()==0:
#            print "Warning, no entries in histogram ",histname
#    except:
#        print "Warning, histogram made no sense ",histname

    return hist
    
def weboutput(channel, name):

    path = "WebOutput/index_"+channel+".html"

    f = open( path ,"a")

    line1 = "<a href=\"http://www.hep.manchester.ac.uk/u/jay/"+channel+"/"+name+"\">\n"
    line2 = "<img src=\""+name+"\", alt=\"Blank\",width=\"304\" height=\"228\" >\n"
    line3 = "</a>"
    line4 = " "

    f.write(line1)
    f.write(line2)
    f.write(line3)
    f.write(line4)

def make_ratio_plot(list_of_histograms, base_histogram, ratio_pad, isNormalised):
    """ Function to draw a ratio plot using the base histogram as the reference                                                                                                    
    and draw it onto the ratio pad. If it's normalised to one, set is Normalised is true """

    from pyHelper import draw_histogram
    from ROOT import TPad, TH1
    TH1.SetDefaultSumw2()
    

    ### Check that required values are filled                                                                                                                                      
    if list_of_histograms == 0:
        print "ERROR make_ratio_plot: Empty list of histograms ",list_of_histograms
    if base_histogram.GetEntries == 0:
        print "ERROR make_ratio_plot: Base histogrsm is empty",base_histogram
    if ratio_pad == 0:
        print "ERROR make_ratio_plot: ratio_pad is empty",ratio_pad

    ### cd to the ratio pad                                                                                                                                                        
    ratio_pad.cd()
    ratio_pad.Draw()

    ### Set sumw2 on all histograms

    if (isNormalised):
        base_histogram_clone = base_histogram.Clone()
        #base_histogram_clone.Sumw2()
        bins = base_histogram_clone.GetNbinsX()
        counter_base = 0
        while counter_base <= bins:
            bin_content = 1
            bin_error = base_histogram.GetBinError(counter_base)
            counter_base = counter_base + 1
            base_histogram_clone.SetBinContent(counter_base, bin_content)
            #base_histogram_clone.SetBinError(counter_base, bin_error)
    
    ###Make the base histogram centered on 1
    else:
        base_histogram_clone = base_histogram.Clone()
        base_histogram_clone.Sumw2()
        bins = base_histogram_clone.GetNbinsX()
        counter_base = 1
        while counter_base <= bins:
            bin_content = 0
            try:
                bin_content = base_histogram.GetBinContent(counter_base)/base_histogram_clone.GetBinContent(counter_base)
            except:
                print "ERROR make_ratio_plot: Something went wrong with the bin normalisation"
                print "ERROR make_ratio_plot: Bin number = ",counter_base
                print "ERROR make_ratio_plot: Base Histogram bin content = ",base_histogram.GetBinContent(counter_base)
                print "ERROR make_ratio_plot: Base Histogram clone bin content = ",base_histogram_clone.GetBinContent(counter_base)
            bin_error = 0
            try:
                bin_error = bin_content/base_histogram_clone.GetBinError(counter_base)
            except:
                print "ERROR make_ratio_plot: Something went wrong with the bin error normalisation"
                print "ERROR make_ratio_plot: Bin number = ",counter_base
                print "ERROR make_ratio_plot: Base Histogram clone bin error = ",base_histogram.GetBinError(counter_base)
            if bin_error == 0 or bin_content == 0:
                print "WARNING make_ratio_plot: Either the bin content or the bin error are set to zero: bin = ",counter_base," bin content = ",bin_content," bin error = ",bin_error
            base_histogram_clone.SetBinContent(counter_base, bin_content)
            base_histogram_clone.SetBinError(counter_base, bin_error)
            counter_base = counter_base + 1

        
    ### Set base histogram's fill properties here ###
    maximum = (base_histogram_clone.GetMaximum())*1.2
    base_histogram_clone.SetMaximum(1.01)
#    base_histogram_clone.SetMaximum(maximum)

    minimum = (base_histogram_clone.GetMinimum())*0.8
    base_histogram_clone.SetMinimum(0.99)
#    base_histogram_clone.SetMinimum(minimum)

    base_histogram_clone.SetFillColor(1)
    base_histogram_clone.SetFillStyle(3004)
    base_histogram_clone.SetMarkerStyle(1)
    #base_histogram_clone.Draw("e2")

    histograms_to_plot = []
    ### Add the other histograms ###
    counter_format = 2 # For setting the fill colour and stuff

    if (1):
        for i in list_of_histograms:
            histo_clone = i.Clone()
            histo_clone.Sumw2()
            bins = histo_clone.GetNbinsX()
            counter_base = 1
            while counter_base <= bins:
                bin_content = 1-(base_histogram.GetBinContent(counter_base) - i.GetBinContent(counter_base))
                bin_error = i.GetBinError(counter_base)
                histo_clone.SetBinContent(counter_base, bin_content)
                histo_clone.SetBinError(counter_base, bin_error)
                counter_base = counter_base + 1
            histo_clone.SetFillStyle(3000)
            histo_clone.SetMarkerStyle(1)
            histograms_to_plot.append(histo_clone)
            #draw_histogram(histo_clone)
            counter_format = counter_format+1     

    else:
        for i in list_of_histograms:
            histo_clone = i.Clone()
            histo_clone.Sumw2()
            bins = histo_clone.GetNbinsX()
            counter_base = 1
            while counter_base <= bins:
                bin_content = 0
                try:
                    bin_content = i.GetBinContent(counter_base)/histo_clone.GetBinContent(counter_base)
                except:
                    print "ERROR make_ratio_plot: Something went wrong with the bin normalisation"
                    print "ERROR make_ratio_plot: Bin number = ",counter_base
                    print "ERROR make_ratio_plot: Base Histogram bin content = ",i.GetBinContent(counter_base)
                    print "ERROR make_ratio_plot: Base Histogram clone bin content = ",histo_clone.GetBinContent(counter_base)
                bin_error = 0
                try:
                    bin_error = bin_content/histo_clone.GetBinError(counter_base)
                except:
                    print "ERROR make_ratio_plot: Something went wrong with the bin error normalisation"
                    print "ERROR make_ratio_plot: Bin number = ",counter_base
                    print "ERROR make_ratio_plot: Base Histogram clone bin error = ",i.GetBinError(counter_base)
                if bin_error == 0 or bin_content == 0:
                    print "WARNING make_ratio_plot: Either the bin content or the bin error are set to zero: bin = ",counter_base," bin content = ",bin_content," bin error = ",bin_error
                histo_clone.SetBinContent(counter_base, bin_content)
                histo_clone.SetBinError(counter_base, bin_error)
                counter_base = counter_base + 1

            histo_clone.SetFillColor(counter_format)
            histo_clone.SetFillStyle(3000)
            histo_clone.SetMarkerStyle(0)
        
            histograms_to_plot.append(histo_clone)
            counter_format = counter_format+1        

    base_histogram_clone.GetYaxis().SetLabelSize(0.1)
    base_histogram_clone.GetXaxis().SetLabelSize(0.1)
    base_histogram_clone.Draw("e2")
    print "Hists to plot",histograms_to_plot
    if len(histograms_to_plot) == 0:
        print "ERROR make_ratio_plot: No comparison histograms to plot!"
    for i in histograms_to_plot:
        print "Drawing Histogram"
        ratio_pad.cd()
        #draw_histogram(i)
        i.SetFillColor(2)
        i.SetLineColor(2)
        i.Draw("SAMEe2")

    print "INFO make_ratio_plot: Pausing for user input (copy the canvas now!)"
    raw_input("Press ENTER to exit)")

    return

def compare_hists (hist1, hist2, doRatio, output_histograms):

    """ Function to compare two histograms with a ratio plot """

    from ROOT import TCanvas, TH1, TLegend, TPad, TLatex
    from py_helper import make_ratio_plot
    
    c1 = TCanvas()
    c1.SetName(hist1.GetName())

    hist1.SetLineStyle(1)
    hist1.SetLineColor(1)
    hist1_err = hist1.Clone()
    hist1_err.SetFillColor(1)
    hist1_err.SetFillStyle(3004)
    hist1_err.SetMarkerStyle(0)
    
    hist2.SetLineStyle(7)
    hist2.SetLineColor(2)
    hist2_err = hist2.Clone()
    hist2_err.SetFillColor(2)
    hist2_err.SetFillStyle(3000)
    hist2_err.SetMarkerStyle(0)

    #Set maximums and minimums

    if hist1.GetMaximum() < hist2.GetMaximum():
        hist1.SetMaximum((hist2.GetMaximum()*1.2))
    else :
        hist1.SetMaximum((hist1.GetMaximum()*1.2))

    if hist1.GetMinimum() < hist2.GetMinimum():
        hist1.SetMinimum((hist2.GetMinimum()*0.8))
    else :
        hist1.SetMinimum((hist2.GetMinimum()*0.8))

    xaxis = hist1.GetXaxis()
    xaxis.SetTitle(hist1.GetTitle())

    text = TLatex(0.3,0.3,"#bf{e\mu channel}")
    legend = TLegend(0.21,0.70,0.46,0.90)
    legend.AddEntry(text, "", "")
    legend.AddEntry(hist1_err, "Spin", "F")
    legend.AddEntry(hist2_err, "No Spin", "F")
    legend.SetFillColor(0)
    

    if (doRatio):

        mainPad = TPad("mainPad","top",0.0,0.2,1.0,1.0)
        ratioPad = TPad("ratioPad","bottom",0.0,0.0,1.0,0.25);
        mainPad.Draw()
        ratioPad.Draw()

        mainPad.cd()

        hist1.GetYaxis().SetNdivisions(5,1,0,False)
        hist1.Draw()
        hist1_err.Draw("SAMEe2")
        hist2.Draw("SAME")
        hist2_err.Draw("SAMEe2")
        
        make_ratio_plot([hist2,hist2],hist1,ratioPad, True)
    
    else :

        hist1.Draw()
        hist1_err.Draw("SAMEe2")
        hist2.Draw("SAME")
        hist2_err.Draw("SAMEe2")
        legend.Draw("SAME")

        raw_input("Press ENTER to exit")

    output_histograms.append(c1)

def write_JSON(hist_data, sumEvents_data,\
               hist_ttbar, sumEvents_ttbar, acceptance,\
               hist_st, sumEvents_st,\
               hist_z, sumEvents_z,\
               hist_ztau, sumEvents_ztau,\
               hist_diboson, sumEvents_diboson,\
               hist_fake, sumEvents_fake,
               hist_name, file_path):
    """ Function to write out everything in JSON format for the cross section analysis """

    import json

    acceptance_data    = [0,0,0,0,0]
    acceptance_ttbar   = [0,0,0,0,0]
    acceptance_st      = [0,0,0,0,0]
    acceptance_z       = [0,0,0,0,0]
    acceptance_ztau    = [0,0,0,0,0]
    acceptance_diboson = [0,0,0,0,0]
    acceptance_fake    = [0,0,0,0,0]

    if not sumEvents_data == 0:
        acceptance_data[4] = hist_data.GetEntries() / sumEvents_data
        if not hist_data.Integral() == 0:
            acceptance_data[0] = (hist_data.GetBinContent(1) / hist_data.Integral()) * acceptance_data[4]
            acceptance_data[1] = (hist_data.GetBinContent(2) / hist_data.Integral()) * acceptance_data[4]            
            acceptance_data[2] = (hist_data.GetBinContent(3) / hist_data.Integral()) * acceptance_data[4]            
            acceptance_data[3] = (hist_data.GetBinContent(4) / hist_data.Integral()) * acceptance_data[4]  

    if not sumEvents_ttbar == 0:
        #acceptance_ttbar[4] = hist_ttbar.Integral() / sumEvents_ttbar
        #acceptance_ttbar[4] = hist_ttbar.GetEntries() / (sumEvents_ttbar * acceptance_scale)# * 0.74) #0.26 is to correct for the pileup weights
        #acceptance_ttbar[4] = hist_ttbar.GetEntries() / (sumEvents_ttbar / acceptance_scale)# * 0.74) #0.26 is to correct for the pileup weights
        #print "JSON",acceptance
        #raw_input("WAIT")
        acceptance_ttbar[4] = acceptance
        if not hist_ttbar.Integral() == 0:
            acceptance_ttbar[0] = (hist_ttbar.GetBinContent(1) / hist_ttbar.Integral()) * acceptance_ttbar[4]
            acceptance_ttbar[1] = (hist_ttbar.GetBinContent(2) / hist_ttbar.Integral()) * acceptance_ttbar[4]            
            acceptance_ttbar[2] = (hist_ttbar.GetBinContent(3) / hist_ttbar.Integral()) * acceptance_ttbar[4]            
            acceptance_ttbar[3] = (hist_ttbar.GetBinContent(4) / hist_ttbar.Integral()) * acceptance_ttbar[4]

    if not sumEvents_st == 0:
        acceptance_st[4] = hist_st.GetEntries() / sumEvents_st
        if not hist_st.Integral() == 0:
            acceptance_st[0] = (hist_st.GetBinContent(1) / hist_st.Integral()) * acceptance_st[4]
            acceptance_st[1] = (hist_st.GetBinContent(2) / hist_st.Integral()) * acceptance_st[4]            
            acceptance_st[2] = (hist_st.GetBinContent(3) / hist_st.Integral()) * acceptance_st[4]            
            acceptance_st[3] = (hist_st.GetBinContent(4) / hist_st.Integral()) * acceptance_st[4]             

    if not sumEvents_z == 0:
        acceptance_z[4] = hist_z.GetEntries() / sumEvents_z
        if not hist_z.Integral() == 0:
            acceptance_z[0] = (hist_z.GetBinContent(1) / hist_z.Integral()) * acceptance_z[4]
            acceptance_z[1] = (hist_z.GetBinContent(2) / hist_z.Integral()) * acceptance_z[4]            
            acceptance_z[2] = (hist_z.GetBinContent(3) / hist_z.Integral()) * acceptance_z[4]            
            acceptance_z[3] = (hist_z.GetBinContent(4) / hist_z.Integral()) * acceptance_z[4]             

    if not sumEvents_ztau == 0:
        acceptance_ztau[4] = hist_ztau.GetEntries() / sumEvents_ztau
        if not hist_ztau.Integral() == 0:
            acceptance_ztau[0] = (hist_ztau.GetBinContent(1) / hist_ztau.Integral()) * acceptance_ztau[4]
            acceptance_ztau[1] = (hist_ztau.GetBinContent(2) / hist_ztau.Integral()) * acceptance_ztau[4]            
            acceptance_ztau[2] = (hist_ztau.GetBinContent(3) / hist_ztau.Integral()) * acceptance_ztau[4]            
            acceptance_ztau[3] = (hist_ztau.GetBinContent(4) / hist_ztau.Integral()) * acceptance_ztau[4] 

    if not sumEvents_diboson == 0:
        acceptance_diboson[4] = hist_diboson.GetEntries() / sumEvents_diboson
        if not hist_diboson.Integral() == 0:
            acceptance_diboson[0] = (hist_diboson.GetBinContent(1) / hist_diboson.Integral()) * acceptance_diboson[4]
            acceptance_diboson[1] = (hist_diboson.GetBinContent(2) / hist_diboson.Integral()) * acceptance_diboson[4]            
            acceptance_diboson[2] = (hist_diboson.GetBinContent(3) / hist_diboson.Integral()) * acceptance_diboson[4]            
            acceptance_diboson[3] = (hist_diboson.GetBinContent(4) / hist_diboson.Integral()) * acceptance_diboson[4] 

    if not sumEvents_fake == 0:
        acceptance_fake[4] = hist_fake.GetEntries() / sumEvents_fake
        if not hist_fake.Integral() == 0:
            acceptance_fake[0] = (hist_fake.GetBinContent(1) / hist_fake.Integral()) * acceptance_fake[4]
            acceptance_fake[1] = (hist_fake.GetBinContent(2) / hist_fake.Integral()) * acceptance_fake[4]            
            acceptance_fake[2] = (hist_fake.GetBinContent(3) / hist_fake.Integral()) * acceptance_fake[4]            
            acceptance_fake[3] = (hist_fake.GetBinContent(4) / hist_fake.Integral()) * acceptance_fake[4]             

    correlation_ttbar = 1.            

    numerator   = 4. * hist_ttbar.Integral() * hist_ttbar.GetBinContent(3)
    denominator = (hist_ttbar.GetBinContent(2) + 2.*hist_ttbar.GetBinContent(3))**2
    
    if not denominator == 0:
        correlation_ttbar = numerator/denominator

    #print "ttbar_entries_1 = ",hist_ttbar.GetBinContent(2)
    #print "ttbar_bin_error = ",hist_ttbar.GetBinError(2)
    #print "propper error   = ",hist_ttbar.GetBinContent(2) * (1./(hist_ttbar.GetBinContent(2)**0.5))
    
    data = { "DATA_ENTRIES_0"           : hist_data.GetBinContent(1),
             "DATA_ENTRIES_1"           : hist_data.GetBinContent(2),
             "DATA_ENTRIES_2"           : hist_data.GetBinContent(3),
             "DATA_ENTRIES_3"           : hist_data.GetBinContent(4),
             "DATA_ENTRIES_TOTAL"       : hist_data.Integral(),
             "DATA_ERROR_0"             : hist_data.GetBinError(1),
             "DATA_ERROR_1"             : hist_data.GetBinError(2),
             "DATA_ERROR_2"             : hist_data.GetBinError(3),
             "DATA_ERROR_3"             : hist_data.GetBinError(4),
             "DATA_ENTRIES_MC_0"        : acceptance_data[0]*sumEvents_data,
             "DATA_ENTRIES_MC_1"        : acceptance_data[1]*sumEvents_data,
             "DATA_ENTRIES_MC_2"        : acceptance_data[2]*sumEvents_data,
             "DATA_ENTRIES_MC_3"        : acceptance_data[3]*sumEvents_data,
             "DATA_ENTRIES_MC_TOTAL"    : sumEvents_data,
             "DATA_ACCEPTANCE_0"        : acceptance_data[0],
             "DATA_ACCEPTANCE_1"        : acceptance_data[1],
             "DATA_ACCEPTANCE_2"        : acceptance_data[2],
             "DATA_ACCEPTANCE_3"        : acceptance_data[3],
             "DATA_ACCEPTANCE_TOTAL"    : acceptance_data[4],
                          
             "TTBAR_ENTRIES_0"          : hist_ttbar.GetBinContent(1),
             "TTBAR_ENTRIES_1"          : hist_ttbar.GetBinContent(2),
             "TTBAR_ENTRIES_2"          : hist_ttbar.GetBinContent(3),
             "TTBAR_ENTRIES_3"          : hist_ttbar.GetBinContent(4),
             "TTBAR_ENTRIES_TOTAL"      : hist_ttbar.Integral(),
             "TTBAR_ERROR_0"            : hist_ttbar.GetBinError(1),
             "TTBAR_ERROR_1"            : hist_ttbar.GetBinError(2),
             "TTBAR_ERROR_2"            : hist_ttbar.GetBinError(3),
             "TTBAR_ERROR_3"            : hist_ttbar.GetBinError(4),
             "TTBAR_ENTRIES_MC_0"       : acceptance_ttbar[0]*sumEvents_ttbar,
             "TTBAR_ENTRIES_MC_1"       : acceptance_ttbar[1]*sumEvents_ttbar,
             "TTBAR_ENTRIES_MC_2"       : acceptance_ttbar[2]*sumEvents_ttbar,
             "TTBAR_ENTRIES_MC_3"       : acceptance_ttbar[3]*sumEvents_ttbar,
             "TTBAR_ENTRIES_MC_TOTAL"   : sumEvents_ttbar,
             "TTBAR_ACCEPTANCE_0"       : acceptance_ttbar[0],
             "TTBAR_ACCEPTANCE_1"       : acceptance_ttbar[1],
             "TTBAR_ACCEPTANCE_2"       : acceptance_ttbar[2],
             "TTBAR_ACCEPTANCE_3"       : acceptance_ttbar[3],
             "TTBAR_ACCEPTANCE_TOTAL"   : acceptance_ttbar[4],
             
             "Z_ENTRIES_0"              : hist_z.GetBinContent(1),
             "Z_ENTRIES_1"              : hist_z.GetBinContent(2),
             "Z_ENTRIES_2"              : hist_z.GetBinContent(3),
             "Z_ENTRIES_3"              : hist_z.GetBinContent(4),
             "Z_ENTRIES_TOTAL"          : hist_z.Integral(), 
             "Z_ERROR_0"                : hist_z.GetBinError(1),
             "Z_ERROR_1"                : hist_z.GetBinError(2),
             "Z_ERROR_2"                : hist_z.GetBinError(3),
             "Z_ERROR_3"                : hist_z.GetBinError(4),
             "Z_ENTRIES_MC_0"           : acceptance_z[0]*sumEvents_z,
             "Z_ENTRIES_MC_1"           : acceptance_z[1]*sumEvents_z,
             "Z_ENTRIES_MC_2"           : acceptance_z[2]*sumEvents_z,
             "Z_ENTRIES_MC_3"           : acceptance_z[3]*sumEvents_z,
             "Z_ENTRIES_MC_TOTAL"       : sumEvents_z,
             "Z_ACCEPTANCE_0"           : acceptance_z[0],
             "Z_ACCEPTANCE_1"           : acceptance_z[1],
             "Z_ACCEPTANCE_2"           : acceptance_z[2],
             "Z_ACCEPTANCE_3"           : acceptance_z[3],
             "Z_ACCEPTANCE_TOTAL"       : acceptance_z[4],
             
             "ZTAU_ENTRIES_0"           : hist_ztau.GetBinContent(1),
             "ZTAU_ENTRIES_1"           : hist_ztau.GetBinContent(2),
             "ZTAU_ENTRIES_2"           : hist_ztau.GetBinContent(3),
             "ZTAU_ENTRIES_3"           : hist_ztau.GetBinContent(4),
             "ZTAU_ENTRIES_TOTAL"       : hist_ztau.Integral(), 
             "ZTAU_ERROR_0"             : hist_ztau.GetBinError(1),
             "ZTAU_ERROR_1"             : hist_ztau.GetBinError(2),
             "ZTAU_ERROR_2"             : hist_ztau.GetBinError(3),
             "ZTAU_ERROR_3"             : hist_ztau.GetBinError(4),
             "ZTAU_ENTRIES_MC_0"        : acceptance_ztau[0]*sumEvents_ztau,
             "ZTAU_ENTRIES_MC_1"        : acceptance_ztau[1]*sumEvents_ztau,
             "ZTAU_ENTRIES_MC_2"        : acceptance_ztau[2]*sumEvents_ztau,
             "ZTAU_ENTRIES_MC_3"        : acceptance_ztau[3]*sumEvents_ztau,
             "ZTAU_ENTRIES_MC_TOTAL"    : sumEvents_ztau,
             "ZTAU_ACCEPTANCE_0"        : acceptance_ztau[0],
             "ZTAU_ACCEPTANCE_1"        : acceptance_ztau[1],
             "ZTAU_ACCEPTANCE_2"        : acceptance_ztau[2],
             "ZTAU_ACCEPTANCE_3"        : acceptance_ztau[3],
             "ZTAU_ACCEPTANCE_TOTAL"    : acceptance_ztau[4],       
             
             "DIBOSON_ENTRIES_0"        : hist_diboson.GetBinContent(1),
             "DIBOSON_ENTRIES_1"        : hist_diboson.GetBinContent(2),
             "DIBOSON_ENTRIES_2"        : hist_diboson.GetBinContent(3),
             "DIBOSON_ENTRIES_3"        : hist_diboson.GetBinContent(4),
             "DIBOSON_ENTRIES_TOTAL"    : hist_diboson.Integral(), 
             "DIBOSON_ERROR_0"          : hist_diboson.GetBinError(1),
             "DIBOSON_ERROR_1"          : hist_diboson.GetBinError(2),
             "DIBOSON_ERROR_2"          : hist_diboson.GetBinError(3),
             "DIBOSON_ERROR_3"          : hist_diboson.GetBinError(4),
             "DIBOSON_ENTRIES_MC_0"     : acceptance_diboson[0]*sumEvents_diboson,
             "DIBOSON_ENTRIES_MC_1"     : acceptance_diboson[1]*sumEvents_diboson,
             "DIBOSON_ENTRIES_MC_2"     : acceptance_diboson[2]*sumEvents_diboson,
             "DIBOSON_ENTRIES_MC_3"     : acceptance_diboson[3]*sumEvents_diboson,
             "DIBOSON_ENTRIES_MC_TOTAL" : sumEvents_diboson,
             "DIBOSON_ACCEPTANCE_0"     : acceptance_diboson[0],
             "DIBOSON_ACCEPTANCE_1"     : acceptance_diboson[1],
             "DIBOSON_ACCEPTANCE_2"     : acceptance_diboson[2],
             "DIBOSON_ACCEPTANCE_3"     : acceptance_diboson[3],
             "DIBOSON_ACCEPTANCE_TOTAL" : acceptance_diboson[4],
             
             "ST_ENTRIES_0"             : hist_st.GetBinContent(1),
             "ST_ENTRIES_1"             : hist_st.GetBinContent(2),
             "ST_ENTRIES_2"             : hist_st.GetBinContent(3),
             "ST_ENTRIES_3"             : hist_st.GetBinContent(4),
             "ST_ENTRIES_TOTAL"         : hist_st.Integral(),
             "ST_ERROR_0"               : hist_st.GetBinError(1),
             "ST_ERROR_1"               : hist_st.GetBinError(2),
             "ST_ERROR_2"               : hist_st.GetBinError(3),
             "ST_ERROR_3"               : hist_st.GetBinError(4),
             "ST_ENTRIES_MC_0"          : acceptance_st[0]*sumEvents_st,
             "ST_ENTRIES_MC_1"          : acceptance_st[1]*sumEvents_st,
             "ST_ENTRIES_MC_2"          : acceptance_st[2]*sumEvents_st,
             "ST_ENTRIES_MC_3"          : acceptance_st[3]*sumEvents_st,
             "ST_ENTRIES_MC_TOTAL"      : sumEvents_st,             
             "ST_ACCEPTANCE_0"          : acceptance_st[0],
             "ST_ACCEPTANCE_1"          : acceptance_st[1],
             "ST_ACCEPTANCE_2"          : acceptance_st[2],
             "ST_ACCEPTANCE_3"          : acceptance_st[3],
             "ST_ACCEPTANCE_TOTAL"      : acceptance_st[4],
             
             "FAKE_ENTRIES_0"           : hist_fake.GetBinContent(1),
             "FAKE_ENTRIES_1"           : hist_fake.GetBinContent(2),
             "FAKE_ENTRIES_2"           : hist_fake.GetBinContent(3),
             "FAKE_ENTRIES_3"           : hist_fake.GetBinContent(4),
             "FAKE_ENTRIES_TOTAL"       : hist_fake.Integral(), 
             "FAKE_ERROR_0"             : hist_fake.GetBinError(1),
             "FAKE_ERROR_1"             : hist_fake.GetBinError(2),
             "FAKE_ERROR_2"             : hist_fake.GetBinError(3),
             "FAKE_ERROR_3"             : hist_fake.GetBinError(4),
             "FAKE_ENTRIES_MC_0"        : acceptance_fake[0]*sumEvents_fake,
             "FAKE_ENTRIES_MC_1"        : acceptance_fake[1]*sumEvents_fake,
             "FAKE_ENTRIES_MC_2"        : acceptance_fake[2]*sumEvents_fake,
             "FAKE_ENTRIES_MC_3"        : acceptance_fake[3]*sumEvents_fake,
             "FAKE_ENTRIES_MC_TOTAL"    : sumEvents_fake,                         
             "FAKE_ACCEPTANCE_0"        : acceptance_fake[0],
             "FAKE_ACCEPTANCE_1"        : acceptance_fake[1],
             "FAKE_ACCEPTANCE_2"        : acceptance_fake[2],
             "FAKE_ACCEPTANCE_3"        : acceptance_fake[3],
             "FAKE_ACCEPTANCE_TOTAL"    : acceptance_fake[4],   

             "CORRELATION"              : correlation_ttbar,
    }

    print data
    with open(file_path + hist_name + ".json", 'w') as f:
        json.dump(data, f)

    return
        

def get_base(syst_type):
   
   base = "MC"

   if syst_type == "central":
      base = "MC"
   if syst_type == "JESUp":
      base = "JESUp"
   if syst_type == "JESDown":
      base = "JESDown"
   if syst_type == "EMIDsigmaup":
      base = "ElIDScaleUp"
   if syst_type == "EMIDsigmadown":
      base = "ElIDScaleDown"
   if syst_type == "EMTRIGsigmaup":
      base = "ElTrigScaleUp"
   if syst_type == "EMTRIGsigmadown":
      base = "ElTrigScaleDown"
   if syst_type == "MUIDsigmaup":
      base = "MuIDScaleUp"
   if syst_type == "MUIDsigmadown":
      base = "MuIDScaleDown"
   if syst_type == "MURECOsigmaup":
      base = "MuRecoScaleUp"
   if syst_type == "MURECOsigmadown":
      base = "MuRecoScaleUp"
   if syst_type == "MUTRIGsigmaup":
      base = "MuTrigScaleUp"
   if syst_type == "MUTRIGsigmadown":
      base = "MuTrigScaleDown"
   if syst_type == "JESUp_0":
      base = "JESUp_0"
   if syst_type == "JESDown_0":
      base = "JESDown_0"
   if syst_type == "JESUp_1":
      base = "JESUp_1"
   if syst_type == "JESDown_1":
      base = "JESDown_1"
   if syst_type == "JESUp_2":
      base = "JESUp_2"
   if syst_type == "JESDown_2":
      base = "JESDown_2"
   if syst_type == "JESUp_3":
      base = "JESUp_3"
   if syst_type == "JESDown_3":
      base = "JESDown_3"
   if syst_type == "JESUp_4":
      base = "JESUp_4"
   if syst_type == "JESDown_4":
      base = "JESDown_4"
   if syst_type == "JESUp_5":
      base = "JESUp_5"
   if syst_type == "JESDown_5":
      base = "JESDown_5"
   if syst_type == "JESUp_6":
      base = "JESUp_6"
   if syst_type == "JESDown_6":
      base = "JESDown_6"
   if syst_type == "JESUp_7":
      base = "JESUp_7"
   if syst_type == "JESDown_7":
      base = "JESDown_7"
   if syst_type == "JESUp_8":
      base = "JESUp_8"
   if syst_type == "JESDown_8":
      base = "JESDown_8"
   if syst_type == "JESUp_9":
      base = "JESUp_9"
   if syst_type == "JESDown_9":
      base = "JESDown_9"
   if syst_type == "JESUp_10":
      base = "JESUp_10"
   if syst_type == "JESDown_10":
      base = "JESDown_10"
   if syst_type == "JESUp_11":
      base = "JESUp_11"
   if syst_type == "JESDown_11":
      base = "JESDown_11"
   if syst_type == "JESUp_12":
      base = "JESUp_12"
   if syst_type == "JESDown_12":
      base = "JESDown_12"
   if syst_type == "JESUp_13":
      base = "JESUp_13"
   if syst_type == "JESDown_13":
      base = "JESDown_13"
   if syst_type == "JESUp_14":
      base = "JESUp_14"
   if syst_type == "JESDown_14":
      base = "JESDown_14"
   if syst_type == "JESUp_15":
      base = "JESUp_15"
   if syst_type == "JESDown_15":
      base = "JESDown_15"
   if syst_type == "JRE":
      base = "JRE"
   if syst_type == "JER":
      base = "JER"
   if syst_type == "MuIDLow":
      base = "MuIDLow"
   if syst_type == "MuIDUp":
      base = "MuIDUp"
   if syst_type == "MuMSLow":
      base = "MuMSLow"
   if syst_type == "ElScaleUp":
      base = "ElScaleUp"
   if syst_type == "ElScaleDown":
      base = "ElScaleDown"
   if syst_type == "ElSmearUp":
      base = "ElSmearUp"
   if syst_type == "ElSmearDown":
      base = "ElSmearDown"


   if syst_type == "JESNP1sigmaup":
      base = "JES1Up"
   if syst_type == "JESNP1sigmadown":
      base = "JES1Down"
   if syst_type == "JESNP2sigmaup":
      base = "JES2Up"
   if syst_type == "JESNP2sigmadown":
      base = "JES2Down"
   if syst_type == "JESNP3sigmaup":
      base = "JES3Up"
   if syst_type == "JESNP3sigmadown":
      base = "JES3Down"
   if syst_type == "JESNP4sigmaup":
      base = "JES4Up"
   if syst_type == "JESNP4sigmadown":
      base = "JES4Down"
   if syst_type == "JESNP5sigmaup":
      base = "JES5Up"
   if syst_type == "JESNP5sigmadown":
      base = "JES5Down"
   if syst_type == "JESNP6sigmaup":
      base = "JES6Up"
   if syst_type == "JESNP6sigmadown":
      base = "JES6Down"
   if syst_type == "JESEISTsigmaup":
      base = "JES7Up"
   if syst_type == "JESEISTsigmadown":
      base = "JES7Down"
   if syst_type == "JESEITHsigmaup":
      base = "JES8Up"
   if syst_type == "JESEITHsigmadown":
      base = "JES8Down"
   if syst_type == "JESSPsigmaup":
      base = "JES9Up"
   if syst_type == "JESSPsigmadown":
      base = "JES9Down"
   if syst_type == "JESRNCsigmaup":
      base = "JES10Up"
   if syst_type == "JESRNCsigmadown":
      base = "JES10Down"
   if syst_type == "JESPUOMsigmaup":
      base = "JES11Up"
   if syst_type == "JESPUOMsigmadown":
      base = "JES11Down"
   if syst_type == "JESPUNVsigmaup":
      base = "JES12Up"
   if syst_type == "JESPUNVsigmadown":
      base = "JES12Down"
   if syst_type == "JESCBsigmaup":
      base = "JES13Up"
   if syst_type == "JESCBsigmadown":
      base = "JES13Down"
   if syst_type == "JESFCsigmaup":
      base = "JES14Up"
   if syst_type == "JESFCsigmadown":
      base = "JES14Down"
   if syst_type == "JESFRsigmaup":
      base = "JES15Up"
   if syst_type == "JESFRsigmadown":
      base = "JES15Down"
   if syst_type == "JESBJsigmaup":
      base = "JES16Up"
   if syst_type == "JESBJsigmadown":
      base = "JES16Down"

   return base

def combine_hists_3( hist1, hist2, hist3, name ):

    """ Function to combine histograms along the X axis """

    from ROOT import TH1D, TMath

    bin_entries = []
    bin_errors  = []
    i = 1

    if hist1.GetNbinsX() != hist2.GetNbinsX():
        print "Warning! Histogram bins are not equal hist 1 = ",hist1.GetNbinsX(),", hist 2 = ",hist2.GetNbinsX()
        #    if hist2.GetNbinsX() != hist3.GetNbinsX():
        #print "Warning! Histogram bins are not equal hist 2 = ",hist2.GetNbinsX(),", hist 3 = ",hist3.GetNbinsX()
        #if hist1.GetNbinsX() != hist3.GetNbinsX():
        #print "Warning! Histogram bins are not equal hist 1 = ",hist1.GetNbinsX(),", hist 3 = ",hist3.GetNbinsX() 

    Nbins = hist1.GetNbinsX()
    if hist2.GetNbinsX() > Nbins:
        Nbins = hist2.GetNbinsX()
    if hist3.GetNbinsX() > Nbins:
        Nbins = hist3.GetNbinsX()        

    while i <= Nbins:
        bin_entries.append(hist1.GetBinContent(i))
        bin_errors.append(hist1.GetBinError(i))
        i = i + 1
    i = 1                      
    while i <= Nbins:
        bin_entries.append(hist2.GetBinContent(i))
        bin_errors.append(hist2.GetBinError(i))
        i = i + 1
    i = 1
    while i <= Nbins:
        bin_entries.append(hist3.GetBinContent(i))
        bin_errors.append(hist3.GetBinError(i))
        i = i +1

    total_entries = hist1.GetEntries() + hist2.GetEntries() + hist3.GetEntries()

    nbins = Nbins*3

#    x_low = hist1.xlow
#    x_high = hist3.xup * 3.

    x_low = 0.
    x_up = TMath.Pi()*3.

    ### Can't set name directly as ROOT prints out a warning (which is annoying but not dangerous)
    temp_name = id_generator()
    histogram = TH1D(temp_name, temp_name, nbins, x_low, x_up)
    histogram.SetName(name)
    histogram.SetTitle(name)

    i = 1
    while i <= nbins:
        histogram.SetBinContent( i, bin_entries[i-1])
        histogram.SetBinError(   i, bin_errors[i-1])
        i = i + 1

    histogram.SetEntries(total_entries)

    return histogram


def combine_hists( hists, name ):

    """ Function to combine histograms along the X axis """

    from ROOT import TH1D, TMath

    bin_entries = []
    bin_errors = []
    nbins = 0
    total_entries = 0

    for hist in hists:
        i = 1
        while i <= hist.GetNbinsX():
            bin_entries.append(hist.GetBinContent(i))
            bin_errors.append(hist.GetBinError(i))
            i = i + 1

        total_entries = total_entries + hist.GetEntries()
        nbins += hist.GetNbinsX()

    x_low = 0.
    x_up = TMath.Pi()*3.

    histogram = TH1D(name, name, nbins, x_low, x_up)
    
    i = 1
    while i <= nbins:
        histogram.SetBinContent(i, bin_entries[i-1])
        histogram.SetBinError(i, bin_errors[i-1])
        i = i + 1

    histogram.SetEntries(total_entries)

    return histogram


def AddModellingPlots(modelling_plots_base, modelling_plots_new):

    """ Function to add modelling plots together """

    from ROOT import TH1D, TH1

    TH1.SetDefaultSumw2()

    length_old = len(modelling_plots_base)
    length_new = len(modelling_plots_new)

    assert length_old == length_new, "AddModellingPlots: Lengths are different!"

    counter = 0

    while counter < length_old:
        modelling_plots_base[counter][0].Add(modelling_plots_new[counter][0])
        counter = counter + 1


        
