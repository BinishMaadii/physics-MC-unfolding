TCanvas *c1 = new TCanvas("c1", "particle distribution", 0,0,900,900);
#include <TH1D.h>
#include <math.h>

void particle_spectrum_plotter()
{
//c1->SetLogy(1); converts into logscale 
gStyle->SetOptStat(0);
c1->SetTickx(1);
c1->SetTicky(1);
c1->SetLeftMargin(0.15);
c1->SetRightMargin(0.12);
c1->SetBorderMode(0);
c1->SetBorderSize(2);
c1->SetFrameBorderMode(0);
c1->SetFrameBorderMode(0);
TH1D *h1 = nullptr;
TFile *particle = nullptr;

particle = new TFile ("/afs/cern.ch/work/b/bbatool/private/nwork/Unfolding_eff/Unfolding/Results_Step5_NLO_prod_ver11_ljetsph_pt.root");

h1 = (TH1D*)particle->Get("truth_distribution");
h1->SetLineColor(kGreen+2);
h1->GetYaxis()->SetTitle("Events");
h1->GetYaxis()->CenterTitle(true);
h1->GetXaxis()->SetTitle("Particle-Level p_{T} (#gamma) [GeV]");
h1->SetLineWidth(3);
h1->Draw("HistE");

TLatex *lex = new TLatex(350,7000,"ljets");

lex->SetTextFont(42);
lex->SetTextSize(0.05);
lex->SetLineWidth(2);
lex->SetLineColor(kBlack);
lex->Draw();

c1->SaveAs("truth_distribution.pdf");











}
