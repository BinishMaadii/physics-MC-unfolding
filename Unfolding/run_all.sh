export ATLAS_LOCAL_ROOT_BASE=/cvmfs/atlas.cern.ch/repo/ATLASLocalRootBase
alias setupATLAS='source ${ATLAS_LOCAL_ROOT_BASE}/user/atlasLocalSetup.sh'
setupATLAS
localSetupROOT 5.34.19-x86_64-slc6-gcc48-opt
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:RooUnfold/
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt numpy"
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt scipy"

#sed -i "s/CHANNELS = .*/CHANNELS = \"sinlepton\"/g" unfold_config.py
#allvar="ph_pt ph_eta dR_lep_ph"
#python Unfold_Step1_unfolding.py do_systematics do_parton obs: $allvar
#python ttyPDFWidth.py do_systematics do_parton obs: $allvar
#python Unfold_Step2_compare.py do_systematics do_parton obs: $allvar
#python Unfold_Step3_plots.py obs: $allvar
#python Unfold_Step4_chi2.py do_systematics do_parton obs: $allvar
#python Unfold_Step5_drawmigeff.py do_parton obs: $allvar
#python Unfold_Step6_bootstrap1.py do_parton obs: ph_pt ph_eta dR_lep_ph 
#python Unfold_Step6_bootstrap2.py

sed -i "s/CHANNELS = .*/CHANNELS = \"dilepton\"/g" unfold_config.py
allvar="ph_pt ph_eta dR_lep_ph dEta_lep dPhi_lep"
python Unfold_Step1_unfolding.py do_systematics do_parton obs: $allvar
python ttyPDFWidth.py do_systematics do_parton obs: $allvar
python Unfold_Step2_compare.py do_systematics do_parton obs: $allvar
python Unfold_Step3_plots.py obs: $allvar
python Unfold_Step4_chi2.py do_systematics do_parton obs: $allvar
python Unfold_Step5_drawmigeff.py do_parton obs: $allvar
python Unfold_Step6_bootstrap1.py do_parton obs: ph_pt ph_eta dR_lep_ph dEta_lep dPhi_lep#python Unfold_Step6_bootstrap2.py
python Unfold_Step6_bootstrap2.py
