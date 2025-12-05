declare -a arr=("ph_pt" "ph_eta" "dR_lep_ph" "dEta_lep" "dPhi_lep")
setupATLAS
localSetupROOT 5.34.19-x86_64-slc6-gcc48-opt
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:RooUnfold/
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt numpy"
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt scipy"

for i in "${arr[@]}"
  do
  python Unfold_Step1_unfolding.py do_systematics do_particle obs: "$i"
  python Unfold_Step2_compare.py do_systematics do_particle obs: "$i"
  python Unfold_Step3_plots.py obs: "$i"
  python Unfold_Step4_chi2.py do_systematics do_particle obs: "$i"
done

