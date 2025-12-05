void particle_eff_ph_pt_ll()
{
//=========Macro generated from canvas: c/c
//=========  (Mon Jan 11 07:21:47 2021) by ROOT version 6.14/04
   TCanvas *c = new TCanvas("c", "c",0,0,600,600);
   gStyle->SetOptStat(0);
   gStyle->SetOptTitle(0);
   c->SetHighLightColor(2);
   c->Range(-2.074074,-0.4,12.74074,1.6);
   c->SetFillColor(0);
   c->SetBorderMode(0);
   c->SetBorderSize(2);
   c->SetTickx(1);
   c->SetTicky(1);
   c->SetLeftMargin(0.14);
   c->SetRightMargin(0.05);
   c->SetTopMargin(0.05);
   c->SetBottomMargin(0.2);
   c->SetFrameBorderMode(0);
   c->SetFrameBorderMode(0);
   


   TH1D *efficiency_new__2 = new TH1D("efficiency_new__2","",12,0,12);
   efficiency_new__2->SetBinContent(1,0.2252478);
   efficiency_new__2->SetBinContent(2,0.2662787);
   efficiency_new__2->SetBinContent(3,0.2828707);
   efficiency_new__2->SetBinContent(4,0.3001108);
   efficiency_new__2->SetBinContent(5,0.3131935);
   efficiency_new__2->SetBinContent(6,0.3254352);
   efficiency_new__2->SetBinContent(7,0.3429538);
   efficiency_new__2->SetBinContent(8,0.3600495);
   efficiency_new__2->SetBinContent(9,0.3785961);
   efficiency_new__2->SetBinContent(10,0.4062286);
   efficiency_new__2->SetBinContent(11,0.4298252);
   efficiency_new__2->SetBinContent(12,0.4587502);
   efficiency_new__2->SetBinError(1,0.001072037);
   efficiency_new__2->SetBinError(2,0.001317844);
   efficiency_new__2->SetBinError(3,0.001502905);
   efficiency_new__2->SetBinError(4,0.001697672);
   efficiency_new__2->SetBinError(5,0.001619459);
   efficiency_new__2->SetBinError(6,0.001726441);
   efficiency_new__2->SetBinError(7,0.00150138);
   efficiency_new__2->SetBinError(8,0.001819667);
   efficiency_new__2->SetBinError(9,0.001383031);
   efficiency_new__2->SetBinError(10,0.00204863);
   efficiency_new__2->SetBinError(11,0.002224497);
   efficiency_new__2->SetBinError(12,0.004231042);
   efficiency_new__2->SetMinimum(0);
   efficiency_new__2->SetMaximum(1.5);
   efficiency_new__2->SetEntries(12);
   efficiency_new__2->SetStats(0);


   
/*
   efficiency_new__2->SetLineColor(9);
   efficiency_new__2->SetLineWidth(3);
   efficiency_new__2->SetMarkerColor(9);
   efficiency_new__2->SetMarkerStyle(22);
   efficiency_new__2->SetMarkerSize(2);
*/
   efficiency_new__2->SetLineColor(9);
   efficiency_new__2->SetLineWidth(2);
   efficiency_new__2->SetMarkerColor(9);
   efficiency_new__2->SetMarkerStyle(22);
   efficiency_new__2->SetMarkerSize(1.5);


   efficiency_new__2->GetXaxis()->SetTitle("p_{T}(#gamma) [GeV]");
   efficiency_new__2->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(8,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(9,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(10,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(11,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(12,"");
   efficiency_new__2->GetXaxis()->SetLabelFont(42);
   efficiency_new__2->GetXaxis()->SetTitleOffset(1.25);
   efficiency_new__2->GetXaxis()->SetTitleFont(42);
   efficiency_new__2->GetYaxis()->SetTitle("Correction");
   efficiency_new__2->GetYaxis()->SetLabelFont(42);
   efficiency_new__2->GetYaxis()->SetTitleOffset(1.3);
   efficiency_new__2->GetYaxis()->SetTitleFont(42);
   efficiency_new__2->GetZaxis()->SetLabelFont(42);
   efficiency_new__2->GetZaxis()->SetLabelSize(0.045);
   efficiency_new__2->GetZaxis()->SetTitleSize(0.05);
   efficiency_new__2->GetZaxis()->SetTitleFont(42);
   efficiency_new__2->Draw("PE HIST");


   TH1D *efficiency_new__4 = new TH1D("efficiency_new__4","",12,0,12);
   efficiency_new__4->SetBinContent(1,0.2458522);
   efficiency_new__4->SetBinContent(2,0.2853116);
   efficiency_new__4->SetBinContent(3,0.3027441);
   efficiency_new__4->SetBinContent(4,0.3248004);
   efficiency_new__4->SetBinContent(5,0.3298208);
   efficiency_new__4->SetBinContent(6,0.3438978);
   efficiency_new__4->SetBinContent(7,0.3561679);
   efficiency_new__4->SetBinContent(8,0.3783756);
   efficiency_new__4->SetBinContent(9,0.3962166);
   efficiency_new__4->SetBinContent(10,0.4164582);
   efficiency_new__4->SetBinContent(11,0.4429172);
   efficiency_new__4->SetBinContent(12,0.4712828);
   efficiency_new__4->SetBinError(1,0.00316909);
   efficiency_new__4->SetBinError(2,0.003788955);
   efficiency_new__4->SetBinError(3,0.004304881);
   efficiency_new__4->SetBinError(4,0.004851451);
   efficiency_new__4->SetBinError(5,0.004615043);
   efficiency_new__4->SetBinError(6,0.004900228);
   efficiency_new__4->SetBinError(7,0.00419306);
   efficiency_new__4->SetBinError(8,0.005135682);
   efficiency_new__4->SetBinError(9,0.00388598);
   efficiency_new__4->SetBinError(10,0.00566427);
   efficiency_new__4->SetBinError(11,0.006193619);
   efficiency_new__4->SetBinError(12,0.0117797);
   efficiency_new__4->SetMinimum(0);
   efficiency_new__4->SetMaximum(1.5);
   efficiency_new__4->SetEntries(12);
   efficiency_new__4->SetStats(0);


   efficiency_new__4->SetLineColor(2);
   efficiency_new__4->SetLineWidth(2);
   efficiency_new__4->SetMarkerColor(2);
   efficiency_new__4->SetMarkerStyle(22);
   efficiency_new__4->SetMarkerSize(1.5);

   efficiency_new__4->GetXaxis()->SetTitle("p_{T}(#gamma) [GeV]");
   efficiency_new__4->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(8,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(9,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(10,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(11,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(12,"");
   efficiency_new__4->GetXaxis()->SetLabelFont(42);
   efficiency_new__4->GetXaxis()->SetTitleOffset(1.25);
   efficiency_new__4->GetXaxis()->SetTitleFont(42);
   efficiency_new__4->GetYaxis()->SetTitle("Correction");
   efficiency_new__4->GetYaxis()->SetLabelFont(42);
   efficiency_new__4->GetYaxis()->SetTitleOffset(1.3);
   efficiency_new__4->GetYaxis()->SetTitleFont(42);
   efficiency_new__4->GetZaxis()->SetLabelFont(42);
   efficiency_new__4->GetZaxis()->SetLabelSize(0.045);
   efficiency_new__4->GetZaxis()->SetTitleSize(0.05);
   efficiency_new__4->GetZaxis()->SetTitleFont(42);
   efficiency_new__4->Draw("PE HIST SAME");



   TH1D *oneMinusfout_new__3 = new TH1D("oneMinusfout_new__3","",12,0,12);
   oneMinusfout_new__3->SetBinContent(1,0.7123401);
   oneMinusfout_new__3->SetBinContent(2,0.7706544);
   oneMinusfout_new__3->SetBinContent(3,0.7779791);
   oneMinusfout_new__3->SetBinContent(4,0.7806359);
   oneMinusfout_new__3->SetBinContent(5,0.7818978);
   oneMinusfout_new__3->SetBinContent(6,0.787606);
   oneMinusfout_new__3->SetBinContent(7,0.7984803);
   oneMinusfout_new__3->SetBinContent(8,0.8122123);
   oneMinusfout_new__3->SetBinContent(9,0.822632);
   oneMinusfout_new__3->SetBinContent(10,0.8390064);
   oneMinusfout_new__3->SetBinContent(11,0.8483147);
   oneMinusfout_new__3->SetBinContent(12,0.8578984);
   oneMinusfout_new__3->SetBinError(1,0.004039605);
   oneMinusfout_new__3->SetBinError(2,0.004514724);
   oneMinusfout_new__3->SetBinError(3,0.004863025);
   oneMinusfout_new__3->SetBinError(4,0.005167501);
   oneMinusfout_new__3->SetBinError(5,0.00470071);
   oneMinusfout_new__3->SetBinError(6,0.004848808);
   oneMinusfout_new__3->SetBinError(7,0.00404167);
   oneMinusfout_new__3->SetBinError(8,0.004728939);
   oneMinusfout_new__3->SetBinError(9,0.003454332);
   oneMinusfout_new__3->SetBinError(10,0.004835651);
   oneMinusfout_new__3->SetBinError(11,0.00498702);
   oneMinusfout_new__3->SetBinError(12,0.008917813);
   oneMinusfout_new__3->SetEntries(12);


   oneMinusfout_new__3->SetLineColor(30);
   oneMinusfout_new__3->SetLineWidth(2);
   oneMinusfout_new__3->SetMarkerColor(30);
   oneMinusfout_new__3->SetMarkerStyle(23);
   oneMinusfout_new__3->SetMarkerSize(1.5);

   oneMinusfout_new__3->GetXaxis()->SetTitle("Reconstruction-level p_{T}(#gamma) [GeV]");
   oneMinusfout_new__3->GetXaxis()->SetLabelFont(42);
   oneMinusfout_new__3->GetXaxis()->SetLabelSize(0.045);
   oneMinusfout_new__3->GetXaxis()->SetTitleSize(0.05);
   oneMinusfout_new__3->GetXaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__3->GetXaxis()->SetTitleFont(42);
   oneMinusfout_new__3->GetYaxis()->SetTitle("Reconstruction-level p_{T}(#gamma) [GeV]");
   oneMinusfout_new__3->GetYaxis()->SetLabelFont(42);
   oneMinusfout_new__3->GetYaxis()->SetLabelSize(0.045);
   oneMinusfout_new__3->GetYaxis()->SetTitleSize(0.05);
   oneMinusfout_new__3->GetYaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__3->GetYaxis()->SetTitleFont(42);
   oneMinusfout_new__3->GetZaxis()->SetLabelFont(42);
   oneMinusfout_new__3->GetZaxis()->SetLabelSize(0.045);
   oneMinusfout_new__3->GetZaxis()->SetTitleSize(0.05);
   oneMinusfout_new__3->GetZaxis()->SetTitleFont(42);
   oneMinusfout_new__3->Draw("PE HIST SAME");




   TH1D *oneMinusfout_new__5 = new TH1D("oneMinusfout_new__5","",12,0,12);
   oneMinusfout_new__5->SetBinContent(1,0.7816383);
   oneMinusfout_new__5->SetBinContent(2,0.8387933);
   oneMinusfout_new__5->SetBinContent(3,0.8388075);
   oneMinusfout_new__5->SetBinContent(4,0.8472764);
   oneMinusfout_new__5->SetBinContent(5,0.8530905);
   oneMinusfout_new__5->SetBinContent(6,0.839898);
   oneMinusfout_new__5->SetBinContent(7,0.8626142);
   oneMinusfout_new__5->SetBinContent(8,0.8702169);
   oneMinusfout_new__5->SetBinContent(9,0.8856381);
   oneMinusfout_new__5->SetBinContent(10,0.896488);
   oneMinusfout_new__5->SetBinContent(11,0.9174557);
   oneMinusfout_new__5->SetBinContent(12,0.9201697);
   oneMinusfout_new__5->SetBinError(1,0.01237403);
   oneMinusfout_new__5->SetBinError(2,0.01348163);
   oneMinusfout_new__5->SetBinError(3,0.01426383);
   oneMinusfout_new__5->SetBinError(4,0.01503814);
   oneMinusfout_new__5->SetBinError(5,0.01399357);
   oneMinusfout_new__5->SetBinError(6,0.01403504);
   oneMinusfout_new__5->SetBinError(7,0.01188016);
   oneMinusfout_new__5->SetBinError(8,0.01359395);
   oneMinusfout_new__5->SetBinError(9,0.01005766);
   oneMinusfout_new__5->SetBinError(10,0.01401486);
   oneMinusfout_new__5->SetBinError(11,0.01461317);
   oneMinusfout_new__5->SetBinError(12,0.02610373);
   oneMinusfout_new__5->SetEntries(12);
   oneMinusfout_new__5->SetStats(0);



   oneMinusfout_new__5->SetLineColor(46);
   oneMinusfout_new__5->SetLineWidth(2);
   oneMinusfout_new__5->SetMarkerColor(46);
   oneMinusfout_new__5->SetMarkerStyle(23);
   oneMinusfout_new__5->SetMarkerSize(1.5);



   oneMinusfout_new__5->GetXaxis()->SetTitle("Reconstruction-level p_{T}(#gamma) [GeV]");
   oneMinusfout_new__5->GetXaxis()->SetLabelFont(42);
   oneMinusfout_new__5->GetXaxis()->SetLabelSize(0.045);
   oneMinusfout_new__5->GetXaxis()->SetTitleSize(0.05);
   oneMinusfout_new__5->GetXaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__5->GetXaxis()->SetTitleFont(42);
   oneMinusfout_new__5->GetYaxis()->SetTitle("Reconstruction-level p_{T}(#gamma) [GeV]");
   oneMinusfout_new__5->GetYaxis()->SetLabelFont(42);
   oneMinusfout_new__5->GetYaxis()->SetLabelSize(0.045);
   oneMinusfout_new__5->GetYaxis()->SetTitleSize(0.05);
   oneMinusfout_new__5->GetYaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__5->GetYaxis()->SetTitleFont(42);
   oneMinusfout_new__5->GetZaxis()->SetLabelFont(42);
   oneMinusfout_new__5->GetZaxis()->SetLabelSize(0.045);
   oneMinusfout_new__5->GetZaxis()->SetTitleSize(0.05);
   oneMinusfout_new__5->GetZaxis()->SetTitleFont(42);
   oneMinusfout_new__5->Draw("PE HIST SAME");



   TLatex *   tex = new TLatex(0.17,0.88,"ATLAS");
tex->SetNDC();
   tex->SetTextFont(72);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
      tex = new TLatex(0.298,0.88,"Simulation Preliminary");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
      tex = new TLatex(0.17,0.83,"#sqrt{s} = 13 TeV");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
      tex = new TLatex(0.17,0.78,"ljets");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
  
 
//   TLegend *leg = new TLegend(0.612096,0.686131,0.863921,0.857143,NULL,"brNDC");
//   leg->SetTextSize(0.04);
   TLegend *leg = new TLegend(0.535117,0.711806,0.892977,0.854167,NULL,"brNDC");
   leg->SetTextSize(0.0347222);

   leg->SetLineColor(0);
   leg->SetLineStyle(1);
   leg->SetLineWidth(1);
   leg->SetFillColor(0);
   leg->SetFillStyle(1001);
   TLegendEntry *entry=leg->AddEntry("oneMinusfout_new","1 - f_{out}NLO_prod","LP");
   entry->SetLineColor(30);
   entry->SetLineStyle(1);
   entry->SetLineWidth(3);
   entry->SetMarkerColor(30);
   entry->SetMarkerStyle(23);
   entry->SetMarkerSize(2);
   entry->SetTextFont(42);

   entry=leg->AddEntry("oneMinusfout_news","1 - f_{out}SMEFT","LP");
   entry->SetLineColor(46);
   entry->SetLineStyle(1);
   entry->SetLineWidth(3);
   entry->SetMarkerColor(46);
   entry->SetMarkerStyle(23);
   entry->SetMarkerSize(2);
   entry->SetTextFont(42);

   entry=leg->AddEntry("efficiency_new","Efficiency_NLO_prod","LP");
   entry->SetLineColor(9);
   entry->SetLineStyle(1);
   entry->SetLineWidth(3);
   entry->SetMarkerColor(9);
   entry->SetMarkerStyle(22);
   entry->SetMarkerSize(2);
   entry->SetTextFont(42);
   entry=leg->AddEntry("efficiency_news","Efficiency_SMEFT","LP");
   entry->SetLineColor(2);
   entry->SetLineStyle(1);
   entry->SetLineWidth(3);
   entry->SetMarkerColor(2);
   entry->SetMarkerStyle(22);
   entry->SetMarkerSize(2);
   entry->SetTextFont(42);




   leg->Draw();
   TText *text = new TText(0,-0.05,"20");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(1,-0.05,"25");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(2,-0.05,"30");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(3,-0.05,"35");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(4,-0.05,"40");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(5,-0.05,"47");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(6,-0.05,"55");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(7,-0.05,"70");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(8,-0.05,"85");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(9,-0.05,"132");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(10,-0.05,"180");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(11,-0.05,"300");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(12,-0.05,"500");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   c->Modified();
   c->cd();
   c->SetSelected(c);
   c -> SaveAs("ph_pt_NLO_SMEFT.pdf");

}
