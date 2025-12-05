###-- Standard text for plots (configure per-analysis) --###

CME_STRING = "#sqrt{s} = 13 TeV"
#LUMI_STRING = "#sqrt{s} = 13 TeV, 36.1 fb^{-1}"
#LUMI_STRING = "#sqrt{s} = 13 TeV, 140.5 fb^{-1}"
LUMI_STRING = "#sqrt{s} = 13 TeV, 139 fb^{-1}"
ATLAS_INT = " Internal Simulation"
ATLAS_PRELIM_SIM = "Simulation Preliminary"
ATLAS_PRELIM     = "Preliminary"
ATLAS_int = " Internal"
ATLAS_work = " Work in progress"
CHANNEL = "dilepton"
# TOP GROUP STANDARD COLOUR SCHEME
DYCOLOUR      = 95
ZECOLOUR      = 95
ZMUCOLOUR     = 95
ZTAUCOLOUR    = 97
DIBOSONCOLOUR = 5
STWTCOLOUR    = 62
STSCHANCOLOUR = 61
STTCHANCOLOUR = 60
TTBARCOLOUR   = 0
TTHCOLOUR     = 2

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
RATIOPADMARGINBOTTOM       = 0.34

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
LEGEND_TOPLEFT_Y           = 0.70
LEGEND_TOPRIGHT_X          = 0.7
LEGEND_TOPRIGHT_Y          = 0.45
LEGEND_WIDTH               = 0.30
LEGEND_HEIGTH              = 0.30

# TEXT SIZES
#TEXTSIZE                   = 0.036
TEXTSIZE                   = 0.05
XLABELSIZE                 = 0.045
YLABELSIZE                 = 0.045
ZLABELSIZE                 = 0.045

YTITLESIZE                 = 0.05
YTITLEOFFSET               = 1.50
XTITLESIZE                 = 0.15
XTITLEOFFSET               = 0.90

BLANK = 0
FONT = 42 

def atlasStyle():

    """ Function to set ATLAS style for ROOT plots """

    from ROOT import TStyle

    atlasStyle = TStyle("ATLAS","Atlas style")

    atlasStyle.SetFrameBorderMode(  BLANK )
    atlasStyle.SetFrameFillColor(   BLANK )
    atlasStyle.SetCanvasBorderMode( BLANK )
    atlasStyle.SetCanvasColor(      BLANK )

    atlasStyle.SetCanvasDefW( CANVASWIDTH )
    atlasStyle.SetCanvasDefH( CANVASHEIGHT_WITHRATIO )
    atlasStyle.SetPadBorderMode( BLANK )
    atlasStyle.SetPadColor(      BLANK )
    atlasStyle.SetStatColor(     BLANK )
    atlasStyle.SetPaperSize( 20, 26 )

    #FIT IN Z AXIS LABEL
    atlasStyle.SetPadTopMargin(    MAINPADMARGINTOP     )
    atlasStyle.SetPadRightMargin(  MAINPADMARGINRIGHT   )
    atlasStyle.SetPadBottomMargin( RATIOPADMARGINBOTTOM )
    atlasStyle.SetPadLeftMargin(   MAINPADMARGINLEFT    )
    atlasStyle.SetTitleXOffset(    YTITLEOFFSET )
    atlasStyle.SetTitleYOffset(    YTITLEOFFSET )
    atlasStyle.SetTextFont( FONT )
    atlasStyle.SetTextSize( TEXTSIZE )
    atlasStyle.SetLabelFont( FONT,"x" )
    atlasStyle.SetTitleFont( FONT,"x" )
    atlasStyle.SetLabelFont( FONT,"y" )
    atlasStyle.SetTitleFont( FONT,"y" )
    atlasStyle.SetLabelFont( FONT,"z" )
    atlasStyle.SetTitleFont( FONT,"z" )
    
    atlasStyle.SetLabelSize( XLABELSIZE,"x" )
    atlasStyle.SetTitleSize( YTITLESIZE,"x" )

    atlasStyle.SetLabelSize( YLABELSIZE,"y" )
    atlasStyle.SetTitleSize( YTITLESIZE,"y" )

    atlasStyle.SetLabelSize( ZLABELSIZE,"z" )
    atlasStyle.SetTitleSize( YTITLESIZE,"z" )

    atlasStyle.SetMarkerStyle(     20 )
    atlasStyle.SetMarkerSize(      1.2 )
    atlasStyle.SetHistLineWidth(   LINEWIDTH )
    atlasStyle.SetLineStyleString( 2,"[12 12]" )
    atlasStyle.SetEndErrorSize(    0.)
    atlasStyle.SetOptTitle(        0 )
    atlasStyle.SetOptStat(         0 )
    atlasStyle.SetOptFit(          0 )
    atlasStyle.SetPadTickX(        1 )
    atlasStyle.SetPadTickY(        1 )
    atlasStyle.SetErrorX(          0.5 )
    #atlasStyle.SetEndErrorSize( 4 )
    
    return atlasStyle


def make_ATLAS_string(x, y, string, size):

    """ Function to make an ATLAS luminosity TLatex Box """

    from ROOT import TLatex

    text = TLatex()
    text.SetNDC()
    text.SetTextColor(1)
    text.SetTextSize(size) #0.03
    text.DrawLatex(x, y, string)




def make_ATLAS_label(x, y, color, pad, size, word, size2 = 2.8):

    """ Function to return an ATLAS style TLatex Object """

    from ROOT import TLatex, TPad

    l = TLatex()
    l.SetNDC()
    l.SetTextFont(72)
    l.SetTextColor(color)
    l.SetTextSize(size)

    l.DrawLatex(x,y,"ATLAS");

    p = TLatex()
    p.SetNDC()
    p.SetTextFont(42)
    p.SetTextSize(size)
    diff = size*size2
    p.DrawLatex(x+diff,y,word)        


def set_palette(name="palette", ncontours=999):

    from ROOT import TColor, gROOT, gStyle
    from array import array
 
    """Set a color palette from a given RGB list
    stops, red, green and blue should all be lists of the same length
    see set_decent_colors for an example"""
 
    if name == "gray" or name == "grayscale":
        stops = [0.00, 0.34, 0.61, 0.84, 1.00]
        red   = [1.00, 0.84, 0.61, 0.34, 0.00]
        green = [1.00, 0.84, 0.61, 0.34, 0.00]
        blue  = [1.00, 0.84, 0.61, 0.34, 0.00]
    elif name == "green":
        stops = [0.000, 0.100, 0.700, 1.000]        
        red   = [1.000, 1.000, 0.476, 0.476]
        green = [1.000, 1.000, 0.760, 0.760]
        blue  = [1.000, 1.000, 0.476, 0.476]
    elif name == "green2":
        stops = [0.000, 0.500, 1.000]
        red   = [0.476, 1.000, 0.476]
        green = [0.476, 1.000, 0.760]
        blue  = [0.760, 1.000, 0.476]
    else:
        # default palette, looks cool
        stops = [0.00, 0.34, 0.61, 0.84, 1.00]
        red   = [0.00, 0.00, 0.87, 1.00, 0.51]
        green = [0.00, 0.81, 1.00, 0.20, 0.00]
        blue  = [0.51, 1.00, 0.12, 0.00, 0.00]
 
    s = array('d', stops)
    r = array('d', red)
    g = array('d', green)
    b = array('d', blue)
 
    npoints = len(s)
    TColor.CreateGradientColorTable(npoints, s, r, g, b, ncontours)
    gStyle.SetNumberContours(ncontours)
