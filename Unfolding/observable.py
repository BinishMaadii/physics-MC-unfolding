from array import array

class Observable():

    """ Helper class to hold information about an observable 

    bins: array of bin edges. For double differential this becomes a list of arrays of bin edges
    nbins: number of bins. For double differential this becomes a list of number of bins

    """

    def __init__(self):
        self.name                           = "ph_pt"
        self.double_differential            = False
        self.latex_name                     = "p_{T}(#gamma)"
	self.root_name                      = "p_{#rm{t}}(#gamma)"
	self.latex_name_axis                     = "p_{T}(#gamma) [GeV]"
        self.reco_project_string            = "d_ph_pt"
        self.particle_project_string        = "particleLevel.d_ph_pt"
        self.parton_project_string          = "truth.d_ph_pt"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99." 
        self.reco_axis_name                 = "Reconstructed-level p_{T}(#gamma) [GeV]"
        self.particle_axis_name             = "Particle-level p_{#rm{T}}(#gamma) [GeV]"
        self.parton_axis_name               = "Parton-level p_{T}(#gamma) [GeV]"
        self.cross_section_name             = "#frac{d#sigma}{d p_{T}(#gamma)} / GeV"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
	self.log_x                          = False
	self.mpl                            = r'Not set '
	self.mpl_xaxis                      = r'Not set '
	self.mpl_cross_section_name         = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""
        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)

    #def __init__(self):

        self.name                           = "ph_eta"
        self.double_differential            = False
        self.latex_name                     = "#eta(#gamma)"
	self.latex_name_axis                = "#eta(#gamma)"
        self.reco_project_string            = "d_ph_eta"
        self.particle_project_string        = "particleLevel.d_ph_eta"
        self.parton_project_string          = "truth.d_ph_eta"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level |#eta|(#gamma)"
        self.particle_axis_name             = "Particle-level |#eta|(#gamma)"
        self.parton_axis_name               = "Parton-level |#eta|(#gamma) "
        self.cross_section_name             = "#frac{d#sigma}{d |#eta|(#gamma)} / bin"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
	self.mpl	                      = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)

        self.name                           = "event_ELD_MVA"
        self.double_differential            = False
        self.latex_name                     = "event level discriminator"
        self.latex_name_axis                = "event level discriminator"
        self.reco_project_string            = "d_event_ELD_MVA"
        self.particle_project_string        = "particleLevel.d_event_ELD_MVA"
        self.parton_project_string          = "truth.d_event_ELD_MVA"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level event_ELD_MVA"
        self.particle_axis_name             = "Particle-level event_ELD_MVA"
        self.parton_axis_name               = "Parton-level event_ELD_MVA "
        self.cross_section_name             = "#frac{d#sigma}{d event_ELD_MVA} / bin"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
	self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)
 
   #def __init__(self):

	self.name                           = "dR_lep_ph"
        self.double_differential            = False
        self.latex_name                     = "#Delta R(#gamma,lep)"
        self.latex_name_axis                     = "#Delta R(#gamma,lep)"
        self.reco_project_string            = "d_dR_lep_ph"
        self.particle_project_string        = "particleLevel.d_dR_lep_ph"
        self.parton_project_string          = "truth.d_dR_lep_ph"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level #Delta R(#gamma,lep)"
        self.particle_axis_name             = "Particle-level #Delta R(#gamma,lep)"
        self.parton_axis_name               = "Parton-level #Delta R(#gamma,lep) "
        self.cross_section_name             = "#frac{d#sigma}{d #Delta R(#gamma,lep)} / bin"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)       

        self.name                           = "dPhi_lep"
        self.double_differential            = False
        self.latex_name                     = "#Delta #Phi(lep,lep)"
        self.latex_name_axis                     = "#Delta Phi(lep,lep)"
        self.reco_project_string            = "d_dPhi_lep"
        self.particle_project_string        = "particleLevel.d_dPhi_lep"
        self.parton_project_string          = "truth.d_dPhi_lep"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level #Delta #Phi(lep,lep)"
        self.particle_axis_name             = "Particle-level #Delta #Phi(lep,lep)"
        self.parton_axis_name               = "Parton-level #Delta #Phi(lep,lep) "
        self.cross_section_name             = "#frac{d#sigma}{d #Delta #Phi(lep,lep)} / bin"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)  
        self.name                           = "dR_lep_lep"
        self.double_differential            = False
        self.latex_name                     = "#Delta R(lep, lep)"
        self.latex_name_axis                     = "#Delta R(lep,lep)"
        self.reco_project_string            = "d_dR_lep_lep"
        self.particle_project_string        = "particleLevel.d_dR_lep_lep"
        self.parton_project_string          = "truth.d_dR_lep_lep"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level #Delta R(lep, lep)"
        self.particle_axis_name             = "Particle-level #Delta R(lep, lep)"
        self.parton_axis_name               = "Parton-level #Delta R(lep, lep) "
        self.cross_section_name             = "#frac{d#sigma}{d #Delta R(lep, lep)} / bin"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)
   # def __init__(self):

        self.name                           = "mLeadJet_ph"
        self.double_differential            = False
        self.latex_name                     = "m(#gamma, leading jet)"
        self.latex_name_axis                     ="m(#gamma, leading jet) [GeV]"
        self.reco_project_string            = "d_mLeadJet_ph"
        self.particle_project_string        = "particleLevel.d_mLeadJet_ph"
        self.parton_project_string          = "truth.d_mLeadJet_ph"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level m(#gamma, leading jet) [GeV]"
        self.particle_axis_name             = "Particle-level m(#gamma, leading jet) [GeV]"
        self.parton_axis_name               = "Parton-level m(#gamma, leading jet) [GeV]"
        self.cross_section_name             = "#frac{d#sigma}{d m(#gamma, leading jet)} / [GeV]"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)

        self.name                           = "dR_bjet_ph"
        self.double_differential            = False
        self.latex_name                     = "#Delta R(b-jet,#gamma)"
        self.latex_name_axis                = "#Delta R(b-jet,#gamma)"
        self.reco_project_string            = "d_dR_bjet_ph"
        self.particle_project_string        = "particleLevel.d_dR_bjet_ph"
        self.parton_project_string          = "truth.d_dR_bjet_ph"
        self.secondary_reco_projections     = [""]
        self.secondary_particle_projections = [""]
        self.secondary_parton_projections   = [""]
        self.secondary_labels               = [""]
        self.dimension                      = len(self.secondary_reco_projections)
        self.neutrino_weighting_cut         = "-99."
        self.reco_axis_name                 = "Reconstructed-level #Delta R(b-jet, #gamma)"
        self.particle_axis_name             = "Particle-level #Delta R(b-jet, #gamma)"
        self.parton_axis_name               = "Parton-level #Delta R(b-jet, #gamma) "
        self.cross_section_name             = "#frac{d#sigma}{d #Delta R(b-jet,#gamma)} / bin"
        self.bins                           = array('d', [-99., 0])
        self.nbins                          = len(self.bins) - 1
        self.secondary_bins                 = []
        self.nbins_double                   = 0 ###-- This should count all bins in all regions --###
        self.bins_low                       = 0.
        self.bins_high                      = 1000.
        self.log_y                          = False
        self.log_x                          = False
        self.mpl_xaxis                      = r'Not set '
        self.mpl_cross_section_name         = r'Not set '
        self.mpl_xaxis                      = r'Not set '
        self.mpl_secondary_labels           = r'$m<12$'
        self.latex_table_header             = ""

        if self.double_differential:
            self.nbins_double = self.nbins * len(self.secondary_reco_projections)

    def set_bins(self, bins):

        """ Function to create arrays and number of bins """

        self.bins = array('d', bins)
        self.nbins = len(self.bins) - 1

    def find_bin_number(self, value_1, value_2):

        """ Function to determine the bin number in a double differential distribution 

        Assume value 1 is for the standard, value 2 is for the secondary differential """

        global_bin    = -1
        local_bin     = -1
        secondary_bin = -1

        ###-- We need to work out the secondary bin first --###
        if value_2 < self.secondary_bins[0]:
            return [global_bin, local_bin, secondary_bin]

        for i in range(0, len(self.secondary_bins)):
            if value_2 < self.secondary_bins[i]:
                secondary_bin = i
                break
        if value_2 > self.secondary_bins[len(self.secondary_bins)-1]: ###-- Catch for when bin is upper overflow --###
            #secondary_bin = len(self.secondary_bins)
            return [global_bin, local_bin, secondary_bin]

        if secondary_bin == -1:
            print "ERROR: Couldn't determine secondary bin for observable",self.name,"with value",value_2
            return [global_bin, local_bin, secondary_bin]

        ###-- Now that we have the secondary bins we can get the local bins that we need --###
        bins = self.bins[secondary_bin-1] ###-- Remember, our binning convention is the same as ROOT, bins start at 1 but lists don't!

        for i in range(0, len(bins)):
            if value_1 < bins[i]:
                local_bin = i + 1
                break
        if value_1 > bins[len(bins)-1]: ###-- Catch for when bin is upper overflow --###
            #local_bin = len(bins)-1
            return [global_bin, local_bin, secondary_bin]            

        if local_bin == -1:
            print "ERROR: Couldn't determine secondary bin for observable",self.name,"with value",value_1
            return [global_bin, local_bin, secondary_bin]

        for i in range(0, len(self.secondary_bins)):
            if not i == secondary_bin -1:
                global_bin = global_bin + self.nbins[i]
            else:
                global_bin = global_bin + local_bin
                break

        return [global_bin, local_bin, secondary_bin]

    def get_boundary_points(self):

        points = []

        if not self.double_differential:
            return []

        counter = 0
        for i in self.bins:
            points.append(len(i)-1 + counter)
            counter = counter + len(i)-1

        return points

    def get_bin_range(self, index):

        """ Function to retrun the range of bins associated with a 2nd dimension differential bin """

        if not self.double_differential:
            return [0, len(self.bins)-1]
        else:
            assert index < len(self.bins),"You asked for a dimension number "+str(index)+"that was higher than the number of bins "+str(len(self.bins)-1)
            start_index = 0.
            end_index   = 0.
            for i in range(0, len(self.bins)):
                if i == index:
                    end_index   = end_index + len(self.bins[i])-1
                    return [int(start_index), int(end_index)]
                else:
                    start_index = start_index + len(self.bins[i])-1
                    end_index   = end_index + len(self.bins[i])-1

    def get_x_values_for_index(self, index):

        if not self.double_differential:
            x_bins = self.bins
        else:
            x_bins = self.bins[index]
        nbins = len(x_bins)

        bin_centers   = []
        bin_widths     = []

        for i in range(0, nbins-1):
            bin_centers.append((x_bins[i+1] - x_bins[i])/2 + x_bins[i])
            bin_widths.append((x_bins[i+1] - x_bins[i])/2)

        return [array('d', bin_centers), array('d', bin_widths)]



         
