# UnfoldInputs

### Description

Framework to perform unfolding and produce

 *  Differential cross-section plots/tabls
 *  Decomposed systematic plots/tables
 *  Correction efficiency and acceptance (1-fout) plots
 *  Migration matrices plots
 *  Chi2 tables
 *  Bootstrap correlation matrix

### Setup

```sh
mkdir Unfolding && cd Unfolding
setupATLAS --quiet
git clone https://:@gitlab.cern.ch:8443/jmeshrek/Unfolding.git
cd Unfolding
localSetupROOT 5.34.19-x86_64-slc6-gcc48-opt
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:RooUnfold/
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt numpy"

python Unfold_Step1_unfolding.py do_systematics do_parton obs: ph_eta

1´- intermediate step (create tty_PDF unct.)

python ttyPDFWidth.py do_systematics do_parton obs: ph_eta

2. mkdir Results_Step2/

mkdir Results_Step2/JSON

lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt numpy"
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt scipy"

python Unfold_Step2_compare.py do_systematics do_parton obs: ph_eta

here you will the full sys and decomposed systematics tables

3. mkdir Results_Step3/

python Unfold_Step3_plots.py obs: ph_eta

here you will the unfolded plot and its corresponding numerical table

4. mkdir Results_Step4/
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt numpy"
lsetup "lcgenv -p LCG_85swan2 x86_64-slc6-gcc49-opt scipy"
python Unfold_Step4_chi2.py do_systematics do_parton obs: ph_eta

here you will find chi2/p-value table and covariance table

5. mkdir Results_Step5/
python Unfold_Step5_drawmigeff.py do_parton obs: ph_eta

here you will get eff/migration plots

6. mkdir Results_Step6/
python Unfold_Step6_bootstrap1.py do_parton obs: ph_eta
python Unfold_Step6_bootstrap2.py

here you will get the bootstrap correlation

7. run_all.sh could do all the jobs in one go
```
