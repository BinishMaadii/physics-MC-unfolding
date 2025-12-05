"""
Module to configure your unfolding analysis, including standard LaTeX test, MC colour schemes etc 
"""

from array import array

##############################
###-- Top-Level configs  --###
##############################

#LUMINOSITY           = 36.09756 ## In fb
#LUMINOSITY           = 140.5 ## In fb
LUMINOSITY           = 139 ## In fb
CHANNELS = "dilepton"
#NUMBER_OF_ITERATIONS = 3
#NUMBER_OF_ITERATIONS = 1
NUMBER_OF_ITERATIONS = 2
REBIN    = 1
normalise = True   ### set to True when normalised
#normalise = False   ### set to True when normalised
PREFIT  = True   ### set True when pre-fit
QUIET = True

##############################
###--     Observables    --###
##############################

# photo pt
if CHANNELS == "dilepton" :
#	bins_ph_pt           = [20,35,50,65,80, 95 ,110,140, 180,300]
#	bins_ph_pt           = [20,30,40,52,65,80,100,125,160,220,300]
#	bins_ph_pt           = [20, 22, 24, 26, 28, 30, 33, 36, 39, 42, 46, 51, 57, 64, 73, 85, 103, 132, 194, 300]
#	bins_ph_pt           = [20, 25, 35, 45, 55, 65 , 75, 85, 95, 105, 115, 125, 135, 145, 155, 165, 175, 185, 195]
#	bins_ph_pt           = [20,23,26,29,32,35,40,45,50,55,65,75,85,100,130,180,300]
#	bins_ph_pt           = [20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200]
#	bins_ph_pt           = [20, 25, 30, 35, 40, 47, 55, 70, 85, 135, 180, 300]
	bins_ph_pt           = [20, 25, 30, 35, 40, 47, 55, 70, 85, 132, 180, 300]
	if not REBIN == 1:
		bins_ph_pt           = [20,300]
if CHANNELS == "sinlepton" or  CHANNELS == "ejets" or  CHANNELS == "mujets":
	bins_ph_pt           = [20,35,50,65,80, 95 ,110,140, 180,300]
	if not REBIN == 1:
		bins_ph_pt           = [20,300]

array_bins_ph_pt    = array('d', bins_ph_pt)
nbins_ph_pt        = len(bins_ph_pt)-1
bins_dr_ph_jet       = [0,0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 1, 2, 3,4,5,6]
array_bins_dr_ph_jet    = array('d', bins_dr_ph_jet)
nbins_dr_ph_jet        = len(bins_dr_ph_jet)-1

# photo eta
if CHANNELS == "dilepton":
#	bins_ph_eta = [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.7, 2.37]
#	bins_ph_eta = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.6, 1.8, 2.1, 2.37]
#	bins_ph_eta = [0.0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.1,1.2,1.4,1.7,2.0,2.37]
#	bins_ph_eta = [0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.05, 1.2, 1.6, 2.0, 2.37]
#	bins_ph_eta = [0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.05, 1.2, 1.55, 1.95, 2.37]
	bins_ph_eta = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.7, 2.37]
	if not REBIN == 1:
		bins_ph_eta          = [0.0,2.37]
if CHANNELS == "sinlepton" or  CHANNELS == "ejets" or  CHANNELS == "mujets":
	bins_ph_eta = [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.7, 2.37]
	if not REBIN == 1:
		bins_ph_eta          = [0.0,2.37]
array_bins_ph_eta    = array('d', bins_ph_eta)
nbins_ph_eta        = len(bins_ph_eta)-1

# dr(photo,lepton)
#bins_dR_lep_ph       =  [1.0,1.2,1.4,1.6,1.8,2.0,2.2,2.4,2.6,6]
#bins_dR_lep_ph       =  [0.4,0.65,0.9,1.15,1.4,1.65,1.9,2.15,2.4,2.65,2.9,3.15,3.4]
#bins_dR_lep_ph       =  [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.4, 2.8, 3.4]
#bins_dR_lep_ph       =  [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.4, 2.8, 4.0]
#bins_dR_lep_ph       =  [0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.2,1.4,1.6,1.8,2.0,2.3,2.7,3.4,5.0]
#bins_dR_lep_ph       =  [0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.2,1.4,1.6,1.8,2.0,2.3,2.7,5.0]
#bins_dR_lep_ph       =  [0.4, 0.55, 0.7, 0.85, 1.0, 1.3, 1.6, 2.0, 2.3, 2.7, 5.0]
bins_dR_lep_ph       =  [0.4, 0.55, 0.7, 0.85, 1.0, 1.3, 1.6, 1.9, 2.3, 2.7, 5.0]
if not REBIN == 1:
#	bins_dR_lep_ph       =  [1.0, 1.6, 2.2 ,6]
#	bins_dR_lep_ph       =  [0.4, 1.6, 2.2 ,3.4]
	bins_dR_lep_ph       =  [0.4, 1.6, 2.2 ,4.0]
array_bins_dR_lep_ph    = array('d', bins_dR_lep_ph)
nbins_dR_lep_ph        = len(bins_dR_lep_ph)-1

# dphi(photo,lepton)
#bins_dPhi_lep       =  [.0, 0.35, 0.70, 1.05, 1.40, 1.75, 2.10, 2.45, 2.8, 3.14]
#bins_dPhi_lep       =  [0.0, 0.4, 0.8, 1.1, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.14]
#bins_dPhi_lep       =  [0.0,0.5,0.9,1.2,1.5,1.7,1.9,2.1,2.3,2.5,2.6,2.7,2.8,2.9,3.0,3.14]
#bins_dPhi_lep       =  [0.0, 0.4, 0.8, 1.1, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.2]
#bins_dPhi_lep       =  [0.0, 0.6, 1.2, 1.5, 1.9, 2.2, 2.5, 2.6, 2.8, 3.0, 3.14]
bins_dPhi_lep       =  [0.0, 0.6, 1.2, 1.6, 1.9, 2.2, 2.4, 2.6, 2.8, 3.0, 3.14]
if not REBIN == 1:
	bins_dPhi_lep       =  [0.0, 0.63, 1.26, 1.89, 2.52, 3.14]	
#	bins_dPhi_lep       =  [0.0, 0.63, 1.26, 1.89, 2.52, 3.2]	
array_bins_dPhi_lep    = array('d', bins_dPhi_lep)
nbins_dPhi_lep        = len(bins_dPhi_lep)-1

# deta(photo,lepton)
#bins_dEta_lep       =  [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.7, 2.5]
#bins_dEta_lep       =  [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 4.5]
#bins_dEta_lep       =  [0.0,0.2,0.4,0.6,0.8,1.0,1.2,1.4,1.6,1.8,2.0,2.2,5.0]
bins_dEta_lep       =  [0.0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.2, 5.0]
array_bins_dEta_lep    = array('d', bins_dEta_lep)
nbins_dEta_lep        = len(bins_dEta_lep)-1

# dR(lep,lep)
bins_dR_lep_lep       = [1., 1.3, 1.6, 1.9, 2.2, 2.5, 2.8, 3.1, 3.4, 5.]
array_bins_dR_lep_lep    = array('d', bins_dR_lep_lep)
nbins_dR_lep_lep        = len(bins_dR_lep_lep)-1

# dR(bjet,photon)
bins_dR_bjet_ph       = [0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6,5.0]
array_bins_dR_bjet_ph    = array('d', bins_dR_bjet_ph)
nbins_dR_bjet_ph        = len(bins_dR_bjet_ph)-1

# m(jet,ph)
bins_mLeadJet_ph     = [25.0, 50., 75., 100., 125., 150., 175., 200., 225., 250., 300.,  400., 600., 800., 1000.]
array_bins_mLeadJet_ph    = array('d', bins_mLeadJet_ph)
nbins_mLeadJet_ph        = len(bins_mLeadJet_ph)-1

# ELD
bins_event_ELD_MVA     = [0, 0.125, 025, 0.375, 0.5, 0.625, 0.75, 0.875, 1]
array_bins_event_ELD_MVA    = array('d', bins_event_ELD_MVA)
nbins_event_ELD_MVA        = len(bins_event_ELD_MVA)-1

# electronpt
bins_el_pt          = [25., 30., 35., 40., 45., 50., 60., 70., 80., 100., 120., 140., 180., 250.]

# muon pt
bins_mu_pt          = [25., 30., 35., 40., 45., 50., 60., 70., 80., 100., 120., 140., 180., 250.]

# jet pt
bins_jet_pt         = [25., 30., 35., 40., 45., 50., 60., 70., 80., 100., 120., 140., 180., 250.]

###-- Construct the observables --###
OBSERVABLES     = [] ###-- Default observables --###
OBSERVABLES_ALL = []
from observable import Observable

observable_ph_pt = Observable()
observable_ph_pt.name                    = "ph_pt"
observable_ph_pt.root_name                       = "p_{T}(#gamma)"
observable_ph_pt.reco_project_string     = "d_ph_pt"
observable_ph_pt.particle_project_string = "d_ph_pt"
observable_ph_pt.parton_project_string   = "d_ph_pt"
observable_ph_pt.latex_name              = "p_{T}(#gamma)"
observable_ph_pt.latex_name_axis              = "p_{T}(#gamma) [GeV]"
observable_ph_pt.reco_axis_name          = "Reconstruction-level p_{T}(#gamma) [GeV]"
observable_ph_pt.particle_axis_name      = "Particle-level p_{T}(#gamma) [GeV]"
observable_ph_pt.parton_axis_name        = "Particle-level p_{T}(#gamma) [GeV]"
observable_ph_pt.cross_section_name             = "#frac{d#sigma}{d p_{T}(#gamma)} [fb / GeV]"
if normalise:
	observable_ph_pt.cross_section_name             = "#frac{1}{#sigma} #upoint #frac{d#sigma}{d p_{T}(#gamma)} [1 / GeV]"
observable_ph_pt.set_bins(bins_ph_pt)
observable_ph_pt.bins_low = 0.
observable_ph_pt.bins_high = 1000.
observable_ph_pt.log_y = True
observable_ph_pt.log_x = True
observable_ph_pt.mpl                        =  r'$p_{\text{T}}(\gamma)$'
observable_ph_pt.mpl_xaxis                  = r'$p_{\text{T}}(\gamma)$\,[Gev]'
observable_ph_pt.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d p_{\text{T}}(\gamma)}$ / GeV'
observable_ph_pt.latex_table_header         = "p_{\\text{T}}(#gamma) [GeV] &  0 -- 25  &  30 -- 35  &  35 -- 40  &  40 -- 45  &  45 -- 55  &  65 -- 80 & 80 -- 95 & 95 -- 120 & 120 -- 160 & 160 -- 300 \\\\ \n"
OBSERVABLES_ALL.append(observable_ph_pt)
OBSERVABLES.append(observable_ph_pt)

observable_ph_eta = Observable()
observable_ph_eta.name                    = "ph_eta"
observable_ph_eta.reco_project_string     = "d_ph_eta"
observable_ph_eta.particle_project_string = "d_ph_eta"
observable_ph_eta.parton_project_string   = "d_ph_eta"
observable_ph_eta.latex_name              = "|#eta(#gamma)|"
observable_ph_eta.latex_name_axis              = "|#eta(#gamma)|"
observable_ph_eta.reco_axis_name          = "Reconstruction-level |#eta(#gamma)|"
observable_ph_eta.particle_axis_name      = "Particle-level |#eta(#gamma)|"
observable_ph_eta.parton_axis_name        = "Parton-level |#eta|"
#observable_ph_eta.cross_section_name             = "#frac{d#sigma}{d |#eta(#gamma)|} [fb / unit of |#eta|]"
observable_ph_eta.cross_section_name             = "#frac{d#sigma}{d |#eta(#gamma)|} [fb]"
if normalise:
	observable_ph_eta.cross_section_name             = "#frac{1}{#sigma} #upoint #frac{d#sigma}{d |#eta(#gamma)|}"
observable_ph_eta.set_bins(bins_ph_eta)
observable_ph_eta.bins_low = 0.
observable_ph_eta.bins_high = 1000.
observable_ph_eta.log_y = True
observable_ph_eta.log_x = True
observable_ph_eta.mpl                        = r'$|\eta|(\gamma)$'
observable_ph_eta.mpl_xaxis                  = r'$|\eta|(\gamma)$'
observable_ph_eta.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d |\eta|(\gamma)}$'
observable_ph_eta.latex_table_header         = "p_{\\text{T}}(#gamma) [GeV] &  0 -- 0.1  &  0.1 -- 0.2  &  0.2 -- 0.3  &  0.3 -- 0.4  &  0.4 -- 0.5  &  0.5 -- 0.6 & 0.6 -- 0.7 & 0.7 -- 0.8 & 0.8 -- 1.0 & 1.2 -- 1.4 & 1.4 -- 1.7 & 1.7 -- 2.0 & 2.0 -- 2.37  \\\\ \n"
OBSERVABLES_ALL.append(observable_ph_eta)
OBSERVABLES.append(observable_ph_eta)

observable_event_ELD_MVA = Observable()
observable_event_ELD_MVA.name                    = "event_ELD_MVA"
observable_event_ELD_MVA.reco_project_string     = "d_event_ELD_MVA"
observable_event_ELD_MVA.particle_project_string = "d_event_ELD_MVA"
observable_event_ELD_MVA.parton_project_string   = "d_event_ELD_MVA"
observable_event_ELD_MVA.latex_name              = "event level discriminator"
observable_event_ELD_MVA.latex_name_axis              = "event level discriminator"
observable_event_ELD_MVA.reco_axis_name          = "Reconstruction-level event level discriminator"
observable_event_ELD_MVA.particle_axis_name      = "Particle-level event level discriminator"
observable_event_ELD_MVA.parton_axis_name        = "Parton-level event level discriminator"
observable_event_ELD_MVA.set_bins(bins_event_ELD_MVA)
observable_event_ELD_MVA.bins_low = 0.
observable_event_ELD_MVA.bins_high = 1000.
observable_event_ELD_MVA.log_y = True
observable_event_ELD_MVA.log_x = True
observable_event_ELD_MVA.mpl_xaxis                  = r'$event level discriminator$'
observable_event_ELD_MVA.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d event level discriminator}$'
observable_event_ELD_MVA.latex_table_header         = "p_{\\text{T}}(#gamma) [GeV] &  0 -- 0.1  &  0.1 -- 0.2  &  0.2 -- 0.3  &  0.3 -- 0.4  &  0.4 -- 0.5  &  0.5 -- 0.6 & 0.6 -- 0.7 & 0.7 -- 0.8 & 0.8 -- 1.0 & 1.2 -- 1.4 & 1.4 -- 1.7 & 1.7 -- 2.0 & 2.0 -- 2.37  \\\\ \n"
OBSERVABLES_ALL.append(observable_event_ELD_MVA)
OBSERVABLES.append(observable_event_ELD_MVA)



observable_dR_lep_ph = Observable()
observable_dR_lep_ph.name                    = "dR_lep_ph"
observable_dR_lep_ph.reco_project_string     = "d_dR_lep_ph"
observable_dR_lep_ph.particle_project_string = "d_dR_lep_ph"
observable_dR_lep_ph.parton_project_string   = "d_dR_lep_ph"
observable_dR_lep_ph.latex_name              = "#DeltaR(#gamma,#it{l})"
observable_dR_lep_ph.latex_name_axis              = "#DeltaR(#gamma,#it{l})"
observable_dR_lep_ph.reco_axis_name          = "Reconstruction-level #DeltaR(#gamma,#it{l})"
observable_dR_lep_ph.particle_axis_name      = "Particle-level #DeltaR(#gamma,#it{l})"
observable_dR_lep_ph.parton_axis_name        = "Parton-level #DeltaR(#gamma,#it{l})"
#observable_dR_lep_ph.cross_section_name      = "#frac{d#sigma}{d #DeltaR(#gamma,#it{l})_{min}} [fb / unit of #DeltaR]"
observable_dR_lep_ph.cross_section_name      = "#frac{d#sigma}{d #DeltaR(#gamma,#it{l})} [fb]"
if normalise:
	observable_dR_lep_ph.cross_section_name      = "#frac{1}{#sigma} #upoint #frac{d#sigma}{d #DeltaR(#gamma,#it{l})}"
if CHANNELS == "sinlepton":
        observable_dR_lep_ph.latex_name_axis              = "#DeltaR(#gamma,#it{l})"
	observable_dR_lep_ph.reco_axis_name          = "Reconstruction-level #DeltaR(#gamma,#it{l})"
	observable_dR_lep_ph.particle_axis_name      = "Particle-level #DeltaR(#gamma,#it{l})"
	observable_dR_lep_ph.parton_axis_name        = "Parton-level #DeltaR(#gamma,#it{l})"
	observable_dR_lep_ph.cross_section_name      = "#frac{d#sigma}{#DeltaR(#gamma,#it{l})} [fb / unit of #DeltaR]"

	if normalise:
	        observable_dR_lep_ph.cross_section_name      = "#frac{1}{#sigma} #upoint #frac{d#sigma}{d#DeltaR(#gamma,#it{l})}"

observable_dR_lep_ph.set_bins(bins_dR_lep_ph)
observable_dR_lep_ph.bins_low = 0.
observable_dR_lep_ph.bins_high = 1000.
observable_dR_lep_ph.log_y = True
observable_dR_lep_ph.mpl                        =  r'$\text{min } \Delta R(\gamma,\text{lep})$'
observable_dR_lep_ph.mpl_xaxis                  = r'$\text{min } \Delta R(\gamma,\text{lep})$'
observable_dR_lep_ph.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d \text{min } \Delta R(\gamma,\text{lep})}$ / Bin'
OBSERVABLES_ALL.append(observable_dR_lep_ph)
OBSERVABLES.append(observable_dR_lep_ph)

observable_dPhi_lep = Observable()
observable_dPhi_lep.name                    = "dPhi_lep"
observable_dPhi_lep.reco_project_string     = "d_dPhi_lep"
observable_dPhi_lep.particle_project_string = "d_dPhi_lep"
observable_dPhi_lep.parton_project_string   = "d_dPhi_lep"
observable_dPhi_lep.latex_name              = "#Delta#phi(#it{l},#it{l})"
observable_dPhi_lep.latex_name_axis              = "#Delta#phi(#it{l},#it{l})"
observable_dPhi_lep.reco_axis_name          = "Reconstruction-level #Delta#phi(#it{l},#it{l})"
observable_dPhi_lep.particle_axis_name      = "Particle-level #Delta#phi(#it{l},#it{l})"
observable_dPhi_lep.parton_axis_name        = "Parton-level #Delta#phi(#it{l},#it{l})"
#observable_dPhi_lep.cross_section_name      = "#frac{d#sigma}{d #Delta#phi(#it{l},#it{l})} [fb / unit of #Delta#phi]"
observable_dPhi_lep.cross_section_name      = "#frac{d#sigma}{d #Delta#phi(#it{l},#it{l})} [fb]"
if normalise:
	observable_dPhi_lep.cross_section_name      = "#frac{1}{#sigma} #upoint #frac{d#sigma}{d #Delta#phi(#it{l},#it{l})}"
observable_dPhi_lep.set_bins(bins_dPhi_lep)
observable_dPhi_lep.bins_low = 0.
observable_dPhi_lep.bins_high = 1000.
observable_dPhi_lep.log_y = True
observable_dPhi_lep.mpl                        =  r'$\Delta \phi(\text{lep},\text{lep})$'
observable_dPhi_lep.mpl_xaxis                  = r'$\Delta \phi(\text{lep},\text{lep})$'
observable_dPhi_lep.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d \Delta \phi(\text{lep},\text{lep})}$ / Bin'
OBSERVABLES_ALL.append(observable_dPhi_lep)
OBSERVABLES.append(observable_dPhi_lep)

observable_dEta_lep = Observable()
observable_dEta_lep.name                    = "dEta_lep"
observable_dEta_lep.reco_project_string     = "d_dEta_lep"
observable_dEta_lep.particle_project_string = "d_dEta_lep"
observable_dEta_lep.parton_project_string   = "d_dEta_lep"
observable_dEta_lep.latex_name              = "|#Delta#eta(#it{l},#it{l})|"
observable_dEta_lep.latex_name_axis              = "|#Delta#eta(#it{l},#it{l})|"
observable_dEta_lep.reco_axis_name          = "Reconstruction-level |#Delta#eta(#it{l},#it{l})|"
observable_dEta_lep.particle_axis_name      = "Particle-level |#Delta#eta(#it{l},#it{l})|"
observable_dEta_lep.parton_axis_name        = "Parton-level |#Delta#eta(#it{l},#it{l})|"
#observable_dEta_lep.cross_section_name      = "#frac{d#sigma}{d |#Delta#eta(#it{l},#it{l})|} [fb / unit of #Delta#eta]"
observable_dEta_lep.cross_section_name      = "#frac{d#sigma}{d |#Delta#eta(#it{l},#it{l})|} [fb]"
if normalise:
	observable_dEta_lep.cross_section_name      = "#frac{1}{#sigma} #upoint #frac{d#sigma}{d |#Delta#eta(#it{l},#it{l})|}"
observable_dEta_lep.set_bins(bins_dEta_lep)
observable_dEta_lep.bins_low = 0.
observable_dEta_lep.bins_high = 1000.
observable_dEta_lep.log_y = True
observable_dEta_lep.mpl                        =  r'$\Delta \eta(\text{lep},\text{lep})$'
observable_dEta_lep.mpl_xaxis                  = r'$\Delta \eta(\text{lep},\text{lep})$'
observable_dEta_lep.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d \Delta \eta(\text{lep},\text{lep})}$ / Bin'
OBSERVABLES_ALL.append(observable_dEta_lep)
OBSERVABLES.append(observable_dEta_lep)

observable_dR_lep_lep = Observable()
observable_dR_lep_lep.name                    = "dR_lep_lep"
observable_dR_lep_lep.reco_project_string     = "d_dR_lep_lep"
observable_dR_lep_lep.particle_project_string = "d_dR_lep_lep"
observable_dR_lep_lep.parton_project_string   = "d_dR_lep_lep"
observable_dR_lep_lep.latex_name              = "#Delta R(lep, lep)"
observable_dR_lep_lep.latex_name_axis              = "#Delta R(lep, lep)"
observable_dR_lep_lep.reco_axis_name          = "Reconstruction-level #Delta R(lep, lep)"
observable_dR_lep_lep.particle_axis_name      = "Particle-level #Delta R(lep, lep)"
observable_dR_lep_lep.parton_axis_name        = "Parton-level #Delta R(lep, lep)"
observable_dR_lep_lep.set_bins(bins_dR_lep_lep)
observable_dR_lep_lep.bins_low = 0.
observable_dR_lep_lep.bins_high = 1000.
observable_dR_lep_lep.log_y = True
OBSERVABLES_ALL.append(observable_dR_lep_lep)
OBSERVABLES.append(observable_dR_lep_lep)

observable_dR_bjet_ph = Observable()
observable_dR_bjet_ph.name                    = "dR_bjet_ph"
observable_dR_bjet_ph.reco_project_string     = "d_dR_bjet_ph"
observable_dR_bjet_ph.particle_project_string = "d_dR_bjet_ph"
observable_dR_bjet_ph.parton_project_string   = "d_dR_bjet_ph"
observable_dR_bjet_ph.parton_project_string   = "d_dR_bjet_ph"
observable_dR_bjet_ph.latex_name_axis             = "#Delta R(b-jet, #gamma)"
observable_dR_bjet_ph.reco_axis_name          = "Reconstruction-level #Delta R(b-jet, #gamma)"
observable_dR_bjet_ph.particle_axis_name      = "Particle-level #Delta R(b-jet, #gamma)"
observable_dR_bjet_ph.parton_axis_name        = "Parton-level #Delta R(b-jet, #gamma)"
observable_dR_bjet_ph.set_bins(bins_dR_bjet_ph)
observable_dR_bjet_ph.bins_low = 0.
observable_dR_bjet_ph.bins_high = 1000.
observable_dR_bjet_ph.log_y = True
OBSERVABLES_ALL.append(observable_dR_bjet_ph)
OBSERVABLES.append(observable_dR_bjet_ph)


observable_mLeadJet_ph = Observable()
observable_mLeadJet_ph.name                    = "mLeadJet_ph"
observable_mLeadJet_ph.reco_project_string     = "d_mLeadJet_ph"
observable_mLeadJet_ph.particle_project_string = "d_mLeadJet_ph"
observable_mLeadJet_ph.parton_project_string   = "d_mLeadJet_ph"
observable_mLeadJet_ph.parton_project_string   = "d_mLeadJet_ph"
observable_mLeadJet_ph.latex_name_axis             = "m(#gamma, leading jet) [GeV]"
observable_mLeadJet_ph.reco_axis_name          = "Reconstruction-level m(#gamma, leading jet) [GeV]"
observable_mLeadJet_ph.particle_axis_name      = "Particle-level m(#gamma, leading jet) [GeV]"
observable_mLeadJet_ph.parton_axis_name        = "Parton-level m(#gamma, leading jet) [GeV]"
observable_mLeadJet_ph.set_bins(bins_mLeadJet_ph)
observable_mLeadJet_ph.bins_low = 0.
observable_mLeadJet_ph.bins_high = 1000.
observable_mLeadJet_ph.log_y = True
observable_mLeadJet_ph.log_x = True
observable_mLeadJet_ph.mpl_xaxis                  = r'$m(\gamma, leading jet)$\,[Gev]'
observable_mLeadJet_ph.mpl_cross_section_name     = r'$\displaystyle\frac{d\sigma}{d m(\gamma, leading jet)}$'
observable_mLeadJet_ph.latex_table_header         = "p_{\\text{T}}(#gamma) [GeV] &  0 -- 30  &  30 -- 70  &  70 -- 120  &  120 -- 180  &  180 -- 250  &  250 -- 11500 \\\\ \n"
OBSERVABLES_ALL.append(observable_mLeadJet_ph)
OBSERVABLES.append(observable_mLeadJet_ph)

def get_observable(name):
    
    """ Function to return a requested observable"""

    for i in OBSERVABLES_ALL:
        if i.name == name:
            return i


    
##################################################
###                 SYSTEMATICS                ###
##################################################

postfitstring = "_postFit"
if PREFIT == True:
    postfitstring = ""

if CHANNELS == "sinlepton":
    LIST_OF_SYSTEMATICS = [ 
    	#"PPT_prompt_Up"+postfitstring,
    	#"PPT_prompt_Down"+postfitstring,
    	#"PPT_hfake_Up"+postfitstring,
    	#"PPT_hfake_Down"+postfitstring,
    	#"PPT_hfake_isolation_Up"+postfitstring,
    	#"PPT_hfake_isolation_Down"+postfitstring,
    	#"PPT_efake_Up"+postfitstring,
    	#"PPT_efake_Down"+postfitstring,
    	"luminosity_Up"+postfitstring,
    	"luminosity_Down"+postfitstring,
    	"EG_SCALE_ALL_SN_Up"+postfitstring,
    	"EG_SCALE_ALL_SN_Down"+postfitstring,
    	"EG_RESOLUTION_ALL_SN_Up"+postfitstring,
    	"EG_RESOLUTION_ALL_SN_Down"+postfitstring,
    	"JET_21NP_JET_BJES_Response_SN_Up"+postfitstring,
    	"JET_21NP_JET_BJES_Response_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_1_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_1_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_2_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_2_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_3_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_3_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_4_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_4_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_5_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_5_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_6_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_6_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_7_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_7_SN_Down"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_8restTerm_SN_Up"+postfitstring,
    	"JET_21NP_JET_EffectiveNP_8restTerm_SN_Down"+postfitstring,
    	"JET_21NP_JET_EtaIntercalibration_Modelling_SN_Up"+postfitstring,
    	"JET_21NP_JET_EtaIntercalibration_Modelling_SN_Down"+postfitstring,
    	"JET_21NP_JET_EtaIntercalibration_NonClosure_SN_Up"+postfitstring,
    	"JET_21NP_JET_EtaIntercalibration_NonClosure_SN_Down"+postfitstring,
    	"JET_21NP_JET_EtaIntercalibration_TotalStat_SN_Up"+postfitstring,
    	"JET_21NP_JET_EtaIntercalibration_TotalStat_SN_Down"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Signal_SN_Up"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Signal_SN_Down"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Hfake_SN_Up"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Hfake_SN_Down"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Efake_SN_Up"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Efake_SN_Down"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Prompt_SN_Up"+postfitstring,
    	"JET_21NP_JET_Flavor_Composition_Prompt_SN_Down"+postfitstring,
    	"JET_21NP_JET_Flavor_Response_SN_Up"+postfitstring,
    	"JET_21NP_JET_Flavor_Response_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_OffsetMu_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_OffsetMu_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_OffsetNPV_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_OffsetNPV_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_PtTerm_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_PtTerm_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_signal_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_signal_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_Hfake_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_Hfake_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_Efake_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_Efake_SN_Down"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_prompt_SN_Up"+postfitstring,
    	"JET_21NP_JET_Pileup_RhoTopology_prompt_SN_Down"+postfitstring,
    	"JET_21NP_JET_PunchThrough_MC15_SN_Up"+postfitstring,
    	"JET_21NP_JET_PunchThrough_MC15_SN_Down"+postfitstring,
    	"JET_21NP_JET_SingleParticle_HighPt_SN_Up"+postfitstring,
    	"JET_21NP_JET_SingleParticle_HighPt_SN_Down"+postfitstring,
    	"JET_JER_SINGLE_NP_SN_Up"+postfitstring,
    	"JET_JER_SINGLE_NP_SN_Down"+postfitstring,
    	"MUON_ID_SN_Up"+postfitstring,
    	"MUON_ID_SN_Down"+postfitstring,
    	"MUON_MS_SN_Up"+postfitstring,
    	"MUON_MS_SN_Down"+postfitstring,
    	"MUON_SAGITTA_RESBIAS_SN_Up"+postfitstring,
    	"MUON_SAGITTA_RESBIAS_SN_Down"+postfitstring,
    	"MUON_SAGITTA_RHO_SN_Up"+postfitstring,
    	"MUON_SAGITTA_RHO_SN_Down"+postfitstring,
    	"MUON_SCALE_SN_Up"+postfitstring,
    	"MUON_SCALE_SN_Down"+postfitstring,
    	"MET_SoftTrk_ResoPara_SN_Up"+postfitstring,
    	"MET_SoftTrk_ResoPara_SN_Down"+postfitstring,
    	"MET_SoftTrk_ResoPerp_SN_Up"+postfitstring,
    	"MET_SoftTrk_ResoPerp_SN_Down"+postfitstring,
    	"MET_SoftTrk_Scale_SN_Up"+postfitstring,
    	"MET_SoftTrk_Scale_SN_Down"+postfitstring,
    	"pileup_SN_Up"+postfitstring,
    	"pileup_SN_Down"+postfitstring,
    	"leptonSF_EL_SF_Trigger_SN_Up"+postfitstring,
    	"leptonSF_EL_SF_Trigger_SN_Down"+postfitstring,
    	"leptonSF_EL_SF_Reco_SN_Up"+postfitstring,
    	"leptonSF_EL_SF_Reco_SN_Down"+postfitstring,
    	"leptonSF_EL_SF_ID_SN_Up"+postfitstring,
    	"leptonSF_EL_SF_ID_SN_Down"+postfitstring,
    	"leptonSF_EL_SF_Isol_SN_Up"+postfitstring,
    	"leptonSF_EL_SF_Isol_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_Trigger_STAT_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_Trigger_STAT_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_Trigger_SYST_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_Trigger_SYST_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_ID_STAT_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_ID_STAT_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_ID_SYST_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_ID_SYST_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_ID_STAT_LOWPT_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_ID_STAT_LOWPT_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_ID_SYST_LOWPT_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_ID_SYST_LOWPT_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_Isol_STAT_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_Isol_STAT_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_Isol_SYST_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_Isol_SYST_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_TTVA_STAT_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_TTVA_STAT_SN_Down"+postfitstring,
    	"leptonSF_MU_SF_TTVA_SYST_SN_Up"+postfitstring,
    	"leptonSF_MU_SF_TTVA_SYST_SN_Down"+postfitstring,
    	"ph_SF_eff_SN_Up"+postfitstring,
    	"ph_SF_eff_SN_Down"+postfitstring,
    	"ph_SF_lowiso_SN_Up"+postfitstring,
    	"ph_SF_lowiso_SN_Down"+postfitstring,
    	"ph_SF_trkiso_SN_Up"+postfitstring,
    	"ph_SF_trkiso_SN_Down"+postfitstring,
    	"jvt_SN_Up"+postfitstring,
    	"jvt_SN_Down"+postfitstring,
    	"bTagSF_Continuous_extrapolation_from_charm_SN_Up"+postfitstring,
    	"bTagSF_Continuous_extrapolation_from_charm_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B0_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B0_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B01_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B01_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B02_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B02_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B03_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B03_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B04_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B04_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B05_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B05_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B06_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B06_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B07_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B07_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B08_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B08_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B09_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B09_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B10_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B10_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B11_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B11_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B12_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B12_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B13_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B13_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B14_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B14_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B15_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B15_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B16_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B16_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B17_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B17_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B18_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B18_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B19_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B19_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B20_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B20_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B21_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B21_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B22_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B22_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B23_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B23_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B24_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B24_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B25_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B25_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B26_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B26_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B27_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B27_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B28_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B28_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B29_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_B29_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C0_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C0_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C1_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C1_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C2_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C2_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C3_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C3_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C4_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C4_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C5_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C5_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C6_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C6_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C7_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C7_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C8_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C8_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C9_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C9_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C10_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C10_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C11_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C11_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C12_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C12_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C13_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C13_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C14_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_C14_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light0_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light0_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light1_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light1_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light2_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light2_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light3_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light3_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light4_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light4_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light5_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light5_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light6_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light6_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light7_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light7_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light8_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light8_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light9_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light9_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light10_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light10_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light11_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light11_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light12_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light12_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light13_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light13_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light14_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light14_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light15_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light15_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light16_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light16_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light17_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light17_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light18_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light18_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light19_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light19_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light20_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light20_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light21_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light21_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light22_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light22_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light23_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light23_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light24_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light24_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light25_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light25_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light26_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light26_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light27_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light27_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light28_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light28_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light29_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light29_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light30_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light30_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light31_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light31_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light32_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light32_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light33_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light33_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light34_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light34_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light35_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light35_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light36_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light36_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light37_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light37_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light38_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light38_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light39_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light39_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light40_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light40_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light41_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light41_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light42_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light42_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light43_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light43_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light44_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light44_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light45_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light45_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light46_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light46_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light47_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light47_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light48_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light48_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light49_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light49_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light50_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light50_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light51_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light51_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light52_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light52_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light53_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light53_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light54_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light54_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light55_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light55_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light56_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light56_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light57_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light57_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light58_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light58_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light59_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light59_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light60_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light60_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light61_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light61_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light62_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light62_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light63_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light63_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light64_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light64_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light65_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light65_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light66_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light66_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light67_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light67_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light68_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light68_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light69_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light69_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light70_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light70_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light71_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light71_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light72_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light72_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light73_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light73_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light74_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light74_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light75_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light75_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light76_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light76_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light77_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light77_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light78_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light78_SN_Down"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light79_SN_Up"+postfitstring,
    	"bTagSF_Continuous_eigenvars_Light79_SN_Down"+postfitstring,
    	"SIGNAL_QCDScale_Up_preFit",
    	"SIGNAL_QCDScale_Down_preFit",
    	"SIGNAL_ISRFSR_Up_preFit",
    	"SIGNAL_ISRFSR_Down_preFit",
    	"SIGNAL_PS_Up_preFit",
    	"SIGNAL_PS_Down_preFit",
	"SIGNAL_PDF_Up_preFit",
	"SIGNAL_PDF_Down_preFit",
	"SIGNAL_MCStat_Up_preFit",
	"SIGNAL_MCStat_Down_preFit",
	"ttbar_ISRFSR_Up"+postfitstring,
	"ttbar_ISRFSR_Down"+postfitstring,
	"ttbar_Sherpa_Up"+postfitstring,
	"ttbar_Sherpa_Down"+postfitstring,
	"ttbar_Scale_Up"+postfitstring,
	"ttbar_Scale_Down"+postfitstring,
    	"hadFake_sf_BkgSubtraction_rest_SN_Up"+postfitstring,
    	"hadFake_sf_BkgSubtraction_rest_SN_Down"+postfitstring,
	"hadFake_dd_1cnv_Up"+postfitstring,
	"hadFake_dd_1cnv_Down"+postfitstring,
	"hadFake_dd_2cnv_Up"+postfitstring,
	"hadFake_dd_2cnv_Down"+postfitstring,
	"hadFake_dd_3cnv_Up"+postfitstring,
	"hadFake_dd_3cnv_Down"+postfitstring,
	"hadFake_dd_4cnv_Up"+postfitstring,
	"hadFake_dd_4cnv_Down"+postfitstring,
	"hadFake_dd_5cnv_Up"+postfitstring,
	"hadFake_dd_5cnv_Down"+postfitstring,
	"hadFake_dd_1uncnv_Up"+postfitstring,
	"hadFake_dd_1uncnv_Down"+postfitstring,
	"hadFake_dd_2uncnv_Up"+postfitstring,
	"hadFake_dd_2uncnv_Down"+postfitstring,
	"hadFake_dd_3uncnv_Up"+postfitstring,
	"hadFake_dd_3uncnv_Down"+postfitstring,
	"hadFake_dd_4uncnv_Up"+postfitstring,
	"hadFake_dd_4uncnv_Down"+postfitstring,
	"hadFake_dd_5uncnv_Up"+postfitstring,
	"hadFake_dd_5uncnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_1cnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_1cnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_2cnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_2cnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_3cnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_3cnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_4cnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_4cnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_5cnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_5cnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_1uncnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_1uncnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_2uncnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_2uncnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_3uncnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_3uncnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_4uncnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_4uncnv_Down"+postfitstring,
	"hadFake_sf_thetaMC_5uncnv_Up"+postfitstring,
	"hadFake_sf_thetaMC_5uncnv_Down"+postfitstring,
    	"efake_sources_SL_Up"+postfitstring,
    	"efake_sources_SL_Down"+postfitstring,
    	"efake_sf_RangeDown_Up"+postfitstring,
    	"efake_sf_RangeDown_Down"+postfitstring,
    	"efake_sf_BkgFunc_Up"+postfitstring,
    	"efake_sf_BkgFunc_Down"+postfitstring,
    	"efake_sf_SigFunc_Up"+postfitstring,
    	"efake_sf_SigFunc_Down"+postfitstring,
    	"efake_sf_TypeC_Up"+postfitstring,
    	"efake_sf_TypeC_Down"+postfitstring,
    	"efake_sf_Stat_Pt2Eta4_Up"+postfitstring,
    	"efake_sf_Stat_Pt2Eta4_Down"+postfitstring,
    	"efake_sf_Stat_Pt3Eta3_Up"+postfitstring,
    	"efake_sf_Stat_Pt3Eta3_Down"+postfitstring,
    	"efake_sf_Stat_Pt4Eta1_Up"+postfitstring,
    	"efake_sf_Stat_Pt4Eta1_Down"+postfitstring,
    	"efake_sf_Stat_Pt4Eta2_Up"+postfitstring,
    	"efake_sf_Stat_Pt4Eta2_Down"+postfitstring,
    	"efake_sf_Stat_Pt4Eta3_Up"+postfitstring,
    	"efake_sf_Stat_Pt4Eta3_Down"+postfitstring,
    	"efake_sf_Stat_Pt4Eta5_Up"+postfitstring,
    	"efake_sf_Stat_Pt4Eta5_Down"+postfitstring,
    	"Lepfake_Up"+postfitstring,
    	"Lepfake_Down"+postfitstring,
    	"Other_Zy_Up"+postfitstring,
    	"Other_Zy_Down"+postfitstring,
    	"Other_VV_Up"+postfitstring,
    	"Other_VV_Down"+postfitstring,
    	"Other_ST_Up"+postfitstring,
    	"Other_ST_Down"+postfitstring,
    	"Other_ttV_Up"+postfitstring,
    	"Other_ttV_Down"+postfitstring,
	"Wphoton_muR_S_Up"+postfitstring,
	"Wphoton_muR_S_Down"+postfitstring,
    ]

if CHANNELS == "sinlepton" and PREFIT == True:
    LIST_OF_SYSTEMATICS += [
    	"Statonly_PostfitWy_Up"+postfitstring,
    	"Statonly_PostfitWy_Down"+postfitstring,
    ]

if CHANNELS == "dilepton":
    LIST_OF_SYSTEMATICS = [ 
	"lumi_Up"+postfitstring,
	"lumi_Down"+postfitstring,
	"weight_pileup_Up"+postfitstring,
	"weight_pileup_Down"+postfitstring,
	"weight_jvt_Up"+postfitstring,
	"weight_jvt_Down"+postfitstring,
	"weight_leptonSF_EL_SF_Trigger_Up"+postfitstring,
	"weight_leptonSF_EL_SF_Trigger_Down"+postfitstring,
	"weight_leptonSF_EL_SF_Reco_Up"+postfitstring,
	"weight_leptonSF_EL_SF_Reco_Down"+postfitstring,
	"weight_leptonSF_EL_SF_ID_Up"+postfitstring,
	"weight_leptonSF_EL_SF_ID_Down"+postfitstring,
	"weight_leptonSF_EL_SF_Isol_Up"+postfitstring,
	"weight_leptonSF_EL_SF_Isol_Down"+postfitstring,
	"weight_leptonSF_MU_SF_Trigger_STAT_Up"+postfitstring,
	"weight_leptonSF_MU_SF_Trigger_STAT_Down"+postfitstring,
	"weight_leptonSF_MU_SF_Trigger_SYST_Up"+postfitstring,
	"weight_leptonSF_MU_SF_Trigger_SYST_Down"+postfitstring,
	"weight_leptonSF_MU_SF_ID_STAT_Up"+postfitstring,
	"weight_leptonSF_MU_SF_ID_STAT_Down"+postfitstring,
	"weight_leptonSF_MU_SF_ID_SYST_Up"+postfitstring,
	"weight_leptonSF_MU_SF_ID_SYST_Down"+postfitstring,
	"weight_leptonSF_MU_SF_ID_STAT_LOWPT_Up"+postfitstring,
	"weight_leptonSF_MU_SF_ID_STAT_LOWPT_Down"+postfitstring,
	"weight_leptonSF_MU_SF_ID_SYST_LOWPT_Up"+postfitstring,
	"weight_leptonSF_MU_SF_ID_SYST_LOWPT_Down"+postfitstring,
	"weight_leptonSF_MU_SF_Isol_STAT_Up"+postfitstring,
	"weight_leptonSF_MU_SF_Isol_STAT_Down"+postfitstring,
	"weight_leptonSF_MU_SF_Isol_SYST_Up"+postfitstring,
	"weight_leptonSF_MU_SF_Isol_SYST_Down"+postfitstring,
	"weight_leptonSF_MU_SF_TTVA_STAT_Up"+postfitstring,
	"weight_leptonSF_MU_SF_TTVA_STAT_Down"+postfitstring,
	"weight_leptonSF_MU_SF_TTVA_SYST_Up"+postfitstring,
	"weight_leptonSF_MU_SF_TTVA_SYST_Down"+postfitstring,
	"weight_photonSF_ID_Up"+postfitstring,
	"weight_photonSF_ID_Down"+postfitstring,
	"weight_photonSF_effIso_Up"+postfitstring,
	"weight_photonSF_effIso_Down"+postfitstring,
	"EG_RESOLUTION_ALL_Up"+postfitstring,
	"EG_RESOLUTION_ALL_Down"+postfitstring,
	"EG_SCALE_AF2_Up"+postfitstring,
	"EG_SCALE_AF2_Down"+postfitstring,
	"EG_SCALE_ALL_Up"+postfitstring,
	"EG_SCALE_ALL_Down"+postfitstring,
    	"CategoryReduction_JET_BJES_Response_Up"+postfitstring,
    	"CategoryReduction_JET_BJES_Response_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Detector1_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Detector1_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Detector2_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Detector2_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Mixed1_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Mixed1_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Mixed2_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Mixed2_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Mixed3_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Mixed3_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling1_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling1_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling2_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling2_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling3_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling3_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling4_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Modelling4_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical1_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical1_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical2_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical2_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical3_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical3_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical4_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical4_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical5_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical5_Down"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical6_Up"+postfitstring,
    	"CategoryReduction_JET_EffectiveNP_Statistical6_Down"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_Modelling_Up"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_Modelling_Down"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_NonClosure_highE_Up"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_NonClosure_highE_Down"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_NonClosure_negEta_Up"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_NonClosure_negEta_Down"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_NonClosure_posEta_Up"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_NonClosure_posEta_Down"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_TotalStat_Up"+postfitstring,
    	"CategoryReduction_JET_EtaIntercalibration_TotalStat_Down"+postfitstring,
    	"CategoryReduction_JET_Flavor_Composition_Up"+postfitstring,
    	"CategoryReduction_JET_Flavor_Composition_Down"+postfitstring,
    	"CategoryReduction_JET_Flavor_Response_Up"+postfitstring,
    	"CategoryReduction_JET_Flavor_Response_Down"+postfitstring,
    	"CategoryReduction_JET_JER_DataVsMC_Up"+postfitstring,
    	"CategoryReduction_JET_JER_DataVsMC_Down"+postfitstring,
    	"CategoryReduction_JET_JER_DataVsMC_AFII_Up"+postfitstring,
    	"CategoryReduction_JET_JER_DataVsMC_AFII_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_1_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_1_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_2_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_2_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_3_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_3_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_4_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_4_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_5_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_5_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_6_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_6_Down"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_7restTerm_Up"+postfitstring,
    	"CategoryReduction_JET_JER_EffectiveNP_7restTerm_Down"+postfitstring,
    	"CategoryReduction_JET_Pileup_OffsetMu_Up"+postfitstring,
    	"CategoryReduction_JET_Pileup_OffsetMu_Down"+postfitstring,
    	"CategoryReduction_JET_Pileup_OffsetNPV_Up"+postfitstring,
    	"CategoryReduction_JET_Pileup_OffsetNPV_Down"+postfitstring,
    	"CategoryReduction_JET_Pileup_PtTerm_Up"+postfitstring,
    	"CategoryReduction_JET_Pileup_PtTerm_Down"+postfitstring,
    	"CategoryReduction_JET_Pileup_RhoTopology_Up"+postfitstring,
    	"CategoryReduction_JET_Pileup_RhoTopology_Down"+postfitstring,
    	"CategoryReduction_JET_PunchThrough_Up"+postfitstring,
    	"CategoryReduction_JET_PunchThrough_Down"+postfitstring,
    	"CategoryReduction_JET_PunchThrough_AFII_Up"+postfitstring,
    	"CategoryReduction_JET_PunchThrough_AFII_Down"+postfitstring,
    	"CategoryReduction_JET_SingleParticle_HighPt_Up"+postfitstring,
    	"CategoryReduction_JET_SingleParticle_HighPt_Down"+postfitstring,
	"MET_SoftTrk_ResoPara_Up"+postfitstring,
	"MET_SoftTrk_ResoPerp_Up"+postfitstring,
	"MET_SoftTrk_Scale_Up"+postfitstring,
	"MET_SoftTrk_Scale_Down"+postfitstring,
	"MUON_ID_Up"+postfitstring,
	"MUON_ID_Down"+postfitstring,
	"MUON_MS_Up"+postfitstring,
	"MUON_MS_Down"+postfitstring,
	"MUON_SAGITTA_RESBIAS_Up"+postfitstring,
	"MUON_SAGITTA_RESBIAS_Down"+postfitstring,
	"MUON_SAGITTA_RHO_Up"+postfitstring,
	"MUON_SAGITTA_RHO_Down"+postfitstring,
	"MUON_SCALE_Up"+postfitstring,
	"MUON_SCALE_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B0_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B0_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B1_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B1_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B2_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B2_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B3_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B3_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B4_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B4_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B5_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B5_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B6_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B6_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B7_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B7_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B8_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B8_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B9_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B9_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B10_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B10_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B11_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B11_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B12_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B12_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B13_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B13_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B14_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B14_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B15_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B15_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B16_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B16_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B17_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B17_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B18_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B18_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B19_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B19_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B20_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B20_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B20_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B20_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B21_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B21_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B22_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B22_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B23_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B23_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B24_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B24_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B25_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B25_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B26_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B26_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B27_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B27_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B28_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B28_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B29_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B29_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B30_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B30_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B31_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B31_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B32_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B32_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B33_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B33_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B34_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B34_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B35_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B35_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B36_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B36_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B37_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B37_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B38_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B38_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B39_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B39_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B40_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B40_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B41_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B41_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B42_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B42_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B43_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B43_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B44_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_B44_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C0_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C0_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C1_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C1_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C2_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C2_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C3_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C3_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C4_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C4_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C5_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C5_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C6_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C6_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C7_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C7_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C8_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C8_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C9_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C9_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C10_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C10_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C11_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C11_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C12_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C12_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C13_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C13_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C14_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C14_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C15_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C15_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C16_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C16_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C17_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C17_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C18_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C18_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C19_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_C19_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light0_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light0_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light1_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light1_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light2_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light2_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light3_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light3_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light4_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light4_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light5_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light5_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light6_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light6_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light7_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light7_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light8_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light8_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light9_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light9_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light10_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light10_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light11_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light11_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light12_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light12_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light13_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light13_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light14_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light14_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light15_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light15_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light16_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light16_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light17_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light17_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light18_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light18_Down"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light19_Up"+postfitstring,
	"weight_bTagSF_MV2c10_Continuous_eigenvars_Light19_Down"+postfitstring,
    ]

