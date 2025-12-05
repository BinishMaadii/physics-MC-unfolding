from ROOT import TColor, kBlack, kMagenta, kGreen, kViolet, kAzure, kPink, kCyan

INCLUDE_PROCESS        = True
DONT_INCLUDE_PROCESS   = False
INCLUDE_ME             = True
DONT_INCLUDE_ME        = False
INCLUDE_PS             = True
DONT_INCLUDE_PS        = False
INCLUDE_PDF            = True
DONT_INCLUDE_PDF       = False
INCLUDE_TUNE           = True
DONT_INCLUDE_TUNE      = False
NO_EXTRA_DETAIL        = ""

#complementing shades of blue
color_blue_1  = TColor(2001,  3.5, 28.6, 87.1) #medium
color_blue_2  = TColor(2002,  2.0, 16.1, 48.6) #darker
color_blue_3  = TColor(2003, 30.2, 47.5, 87.1) #lighter

#complementing shades of green
color_green_1 = TColor(2011,  0.0, 67.5,  0.0) #medium
color_green_2 = TColor(2012,  0.0, 38.4,  0.0) #darker
color_green_3 = TColor(2013,  0.0, 98.8,  0.0) #lighter
color_green_4 = TColor(2014,  0.0, 82.4,  0.0) #alternate central

#complementing shades of red
color_red_1   = TColor(2021, 83.5,  0.0,  2.0) #medium
color_red_2   = TColor(2022, 47.5,  0.0,  1.2) #darker
color_red_3   = TColor(2023, 99.2,  0.0,  2.4) #lighter

new_orange_int = int(3000)
new_blue_int   = int(3001)
new_yellow_int = int(3002)
new_red_int    = int(3003)
new_purple_int = int(3004)

new_orange = TColor(new_orange_int, 253./255., 097./255., 008./255.)
new_yellow = TColor(new_yellow_int, 253./255., 228./255., 068./255.)
new_blue   = TColor(new_blue_int,   008./255., 163./255., 253./255.)
#new_red    = TColor(new_red_int,    253./255., 008./255., 040./255.)
new_red    = TColor(new_red_int,    204./255., 000./255., 000./255.)


sample_colors = { "ttbar:powheg_pythia:ct10:mc12b:auet2:hdamp":kMagenta+1,
                  "ttbar:powheg_pythia:hera:mc12b:auet2":kBlack,
                  "ttbar:powheg_pythia:ct10:mc12a":kMagenta+3,

                  "ttbar:mcanlo_herwig:ct10:mc12a:auet2":kGreen+3,
                  
                  "ttbar:powheg_pythia:ct10:mc12a:P2011C_baseline":kViolet-3,
                  "ttbar:powheg_pythia:ct10:mc12a:P2011C_lowCR":kAzure-3,
                  "ttbar:powheg_pythia:ct10:mc12a:P2011C_mpiHi":kPink-3,

                 "single_top":62,
                 #"single_top":new_blue_int,
                 "diboson":5,
                 # "diboson":new_yellow_int,
                  "fake":9,
                  "drell_yan":95,
                 #"drell_yan":new_orange_int,
                 #"ztautau":97,
                  "ztautau":new_red_int,
                  "background":35,
                  "zbb":kGreen-3,
                  "zcc":kCyan-3,
                  "expected":0,
                  "data":0}

LINEWIDTH     = 2
LINESTYLE     = 1

# TCANVAS SIZES
CANVASWIDTH                = 840
CANVASHEIGHT_NORATIO       = 660
CANVASHEIGHT_WITHRATIO     = 825
MAINPADMARGINLEFT          = 0.16
MAINPADMARGINRIGHT         = 0.05
MAINPADMARGINTOP           = 0.05
MAINPADMARGINBOTOMNORATIO  = 0.16
MAINPADMARGINBOTOMRATIO    = 0.0
RATIOPADMARGINLEFT         = 0.16
RATIOPADMARGINRIGHT        = 0.05
RATIOPADMARGINTOP          = 0.0
RATIOPADMARGINBOTOM        = 0.34

MAINPADXLOW                = 0.0 
MAINPADXHIGH               = 1.0
MAINPADYLOW                = 0.26
MAINPADYHIGH               = 1.0 
RATIOPADXLOW               = 0.0 
RATIOPADXHIGH              = 1.0
RATIOPADYLOW               = 0.0
RATIOPADYHIGH              = 0.24 

# LABELS
ATLASLABEL_TOPLEFT_X       = 0
ATLASLABEL_TOPLEFT_Y       = 0
ATLASLABEL_TOPLEFT_WIDTH   = 0
ATLASLABEL_TOPLEFT_HEGITH  = 0

ATLASLABEL_TOPRIGHT_X      = 0
ATLASLABEL_TOPRIGHT_Y      = 0
ATLASLABEL_TOPRIGHT_WIDTH  = 0
ATLASLABEL_TOPRIGHT_HEGITH = 0

# LEGENDS
LEGEND_TOPLEFT_X           = 0.2
LEGEND_TOPLEFT_Y           = 0.92
#LEGEND_TOPRIGHT_X          = 0.7
#LEGEND_TOPRIGHT_Y          = 0.92
LEGEND_TOPRIGHT_X          = 0.6 #new lumi correction (removed L)
LEGEND_TOPRIGHT_Y          = 0.92
LEGEND_WIDTH               = 0.25
LEGEND_HEIGHT              = 0.35

# TEXT SIZES
TEXTSIZE                   = 0.036
XLABELSIZE                 = 0.045
YLABELSIZE                 = 0.045

YTITLESIZE                 = 0.05
YTITLEOFFSET               = 1.50
XTITLESIZE                 = 0.15
XTITLEOFFSET               = 0.90

def get_legend_label(sample,
                     include_process,
                     include_matrix_element,
                     include_parton_shower,
                     include_pdf,
                     include_tune,
                     extra_detail):
    
    """ Creates a legend label """
    legend_string = ""
    if include_process:
        if "ttbar" in sample:
            legend_string = legend_string + "t#bar{t} "
        if "diboson" in sample:
            legend_string = legend_string + "Diboson "
            #legend_string = legend_string + "WW/WZ/ZZ "
        if "fake" in sample:
            legend_string = legend_string + "Fakes "
        if "single_top" in sample:
            #            legend_string = legend_string + "Wt "            
            legend_string = legend_string + "Single top "            
        if "drell_yan" in sample:
            legend_string = legend_string + "Z/#gamma^{*}#rightarrow e^{+}e^{-}/#mu^{+}#mu^{-} "            
        if "ztautau" in sample:
            legend_string = legend_string + "Z/#gamma^{*}#rightarrow #tau^{+}#tau^{-} "
        if "zbb" in sample:
            legend_string = legend_string + "Z/#gamma^{*}#rightarrow ll + b#bar{b}"
        if "zcc" in sample:
            legend_string = legend_string + "Z/#gamma^{*}#rightarrow ll + c#bar{c}"            
        if "background" in sample:
            legend_string = legend_string + "Background "
        if "data" in sample:
            #            legend_string = legend_string + "Data "
            legend_string = legend_string + "Data 2015"
            
    if include_matrix_element:
        if "powheg" in sample:     
            legend_string = legend_string + "Pow"       
        if "mcanlo" in sample:     
            legend_string = legend_string + "MCNLO"
        if "alpgen" in sample:
            legend_string = legend_string + "Alp"
        if "sherpa" in sample:
            legend_string = legend_string + "Shrp"

    if include_pdf:
        if "ct10" in sample:
            legend_string = legend_string + "_{CT10} "
        if "hera" in sample:
            legend_string = legend_string + "_{HERA} "            
        if "nnpdf" in sample:
            legend_string = legend_string + "_{NNPDF2.3} "                        
        if "mstw" in sample:
            legend_string = legend_string + "_{MSTW2008} "   

    if include_parton_shower:
        if "pythia" in sample:
            legend_string = legend_string + "+Pythia "
        if "herwig" in sample:
            legend_string = legend_string + "+Herwig "

             

    if include_tune:
        if "auet2" in sample:
            legend_string = legend_string + "AUET2 "
        if "P2011C_baseline" in sample:
            legend_string = legend_string + "P2011C_{base} "            
        if "P2011C_lowCR" in sample:
            legend_string = legend_string + "P2011C_{lowCR} "                        
        if "P2011C_mpiHi" in sample:
            legend_string = legend_string + "P2011C_{mpiHi} "                                    
    
    if not extra_detail == "":
        legend_string = legend_string + extra_detail
    return legend_string

def get_legend_label_13(sample,
                        include_process,
                        include_matrix_element,
                        include_parton_shower,
                        include_pdf,
                        include_tune,
                        extra_detail):
    
    """ Creates a legend label """
    legend_string = ""
    if include_process:
        if "ttbar" in sample:
            legend_string = legend_string + "t#bar{t}"
        if "diboson" in sample:
            legend_string = legend_string + "Diboson"
            #legend_string = legend_string + "Diboson"
        if "fake" in sample:
            #legend_string = legend_string + "Fakes"
            #legend_string = legend_string + "fakes"
            legend_string = legend_string + "Non-prompt"
        if "single_top" in sample:
            #legend_string = legend_string + "Wt"            
            legend_string = legend_string + "Single top"            
        if "drell_yan" in sample:
            legend_string = "Z + jets"
            #legend_string = legend_string + "Drell-Yan (ee,#mu#mu)"
            #legend_string = legend_string + "Z/#gamma^{*}#rightarrow e^{+}e^{-}/#mu^{+}#mu^{-} (LF)"            
        if "ztautau" in sample:
            legend_string = legend_string + "Drell-Yan (#tau#tau)"
            #legend_string = legend_string + "Z/#gamma^{*}#rightarrow #tau^{+}#tau^{-} (incl.)"
        if "zbb" in sample:
            legend_string = legend_string + "Z/#gamma^{*}#rightarrow ll (B Filter)"
        if "zcc" in sample:
            legend_string = legend_string + "Z/#gamma^{*}#rightarrow ll (C Filter)"            
        if "background" in sample:
            legend_string = legend_string + "Background"
        if "data" in sample:
            #legend_string = legend_string + "Data"
            legend_string = legend_string + "Data 2015"
            
    if include_matrix_element:
        if "powheg" in sample:     
            legend_string = legend_string + " POWHEG"       
        if "mcanlo" in sample:     
            legend_string = legend_string + " MCNLO"
        if "alpgen" in sample:
            legend_string = legend_string + " ALPGEN"
        if "sherpa" in sample:
            legend_string = legend_string + " SHERPA"
        if "madgraph" in sample:
            legend_string = legend_string + " MADGRAPH"            

    if include_pdf:
        if "ct10" in sample:
            legend_string = legend_string + "_{CT10} "
        if "hera" in sample:
            legend_string = legend_string + "_{HERA} "            
        if "nnpdf" in sample:
            legend_string = legend_string + "_{NNPDF2.3} "                        
        if "mstw" in sample:
            legend_string = legend_string + "_{MSTW2008} "   

    if include_parton_shower:
        if "pythia" in sample:
            legend_string = legend_string + "+Pythia "
        if "herwig" in sample:
            legend_string = legend_string + "+Herwig "

    if include_tune:
        if "auet2" in sample:
            legend_string = legend_string + "AUET2 "
        if "P2011C_baseline" in sample:
            legend_string = legend_string + "P2011C_{base} "            
        if "P2011C_lowCR" in sample:
            legend_string = legend_string + "P2011C_{lowCR} "                        
        if "P2011C_mpiHi" in sample:
            legend_string = legend_string + "P2011C_{mpiHi} "                                    
    
    if not extra_detail == "":
        legend_string = legend_string + extra_detail
    return legend_string

def format_histogram(histogram, sample):
    """ Function to format a histogram, based on it's sample number """

    from plotting_styles import *
    from py_helper import *
    from ROOT import TH1D
    
    histogram.SetLineWidth(LINEWIDTH)
    if ":PRIMARY" in sample:
        histogram.SetLineColor(1)
        histogram.SetMarkerColor(1)
    else:
        if "ttbar" in sample:
            histogram.SetLineColor(sample_colors[sample])
            histogram.SetMarkerColor(sample_colors[sample])
        else:
            histogram.SetFillColor(sample_colors[sample])

    # Now correct for variable bin widths #
    #i = 0
    #bin_width = histogram.GetXaxis().GetBinWidth(1)
    #break_loop = True
    #while i < histogram.GetNbinsX() and break_loop:
    #    if histogram.GetXaxis().GetBinWidth(i) != bin_width:
    #       factor = 1.
    #       histogram  = divide_by_bin_width(histogram, factor)
    #       break_loop = False
    #    i = i + 1
    #    yaxis_label = "Events / Bin Width"

    #    histogram.GetYaxis().SetTitle(yaxis_label)
    #    histogram.GetYaxis().SetLabelSize(0.06)
    
    return histogram
 










