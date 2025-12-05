void particle_eff_ph_eta_ll()
{
//=========Macro generated from canvas: c/c
//=========  (Mon Jan 11 07:23:37 2021) by ROOT version 6.14/04
   TCanvas *c = new TCanvas("c", "c",0,0,600,600);
   gStyle->SetOptStat(0);
   gStyle->SetOptTitle(0);
   c->SetHighLightColor(2);
   c->Range(-1.382716,-0.4,8.493827,1.6);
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
   

   TH1D *efficiency_new__2 = new TH1D("efficiency_new__2","",8,0,8);
   efficiency_new__2->SetBinContent(1,0.324209);
   efficiency_new__2->SetBinContent(2,0.3288449);
   efficiency_new__2->SetBinContent(3,0.3326846);
   efficiency_new__2->SetBinContent(4,0.3351678);
   efficiency_new__2->SetBinContent(5,0.3302142);
   efficiency_new__2->SetBinContent(6,0.3453105);
   efficiency_new__2->SetBinContent(7,0.3207351);
   efficiency_new__2->SetBinContent(8,0.3132801);
   efficiency_new__2->SetBinError(1,0.001238782);
   efficiency_new__2->SetBinError(2,0.001263466);
   efficiency_new__2->SetBinError(3,0.001307158);
   efficiency_new__2->SetBinError(4,0.001365423);
   efficiency_new__2->SetBinError(5,0.001429293);
   efficiency_new__2->SetBinError(6,0.00157184);
   efficiency_new__2->SetBinError(7,0.001311924);
   efficiency_new__2->SetBinError(8,0.001262445);
   efficiency_new__2->SetMinimum(0);
   efficiency_new__2->SetMaximum(1.5);
   efficiency_new__2->SetEntries(8);
   efficiency_new__2->SetStats(0);

   efficiency_new__2->SetLineColor(9);
   efficiency_new__2->SetLineWidth(2);
   efficiency_new__2->SetMarkerColor(9);
   efficiency_new__2->SetMarkerStyle(22);
   efficiency_new__2->SetMarkerSize(1.5);


   efficiency_new__2->GetXaxis()->SetTitle("|#eta(#gamma)|");
   efficiency_new__2->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(8,"");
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


   TH1D *efficiency_new__4 = new TH1D("efficiency_new__4","",8,0,8);
   efficiency_new__4->SetBinContent(1,0.3392081);
   efficiency_new__4->SetBinContent(2,0.3474593);
   efficiency_new__4->SetBinContent(3,0.3543353);
   efficiency_new__4->SetBinContent(4,0.3521997);
   efficiency_new__4->SetBinContent(5,0.3454654);
   efficiency_new__4->SetBinContent(6,0.3670972);
   efficiency_new__4->SetBinContent(7,0.3404752);
   efficiency_new__4->SetBinContent(8,0.3304125);
   efficiency_new__4->SetBinError(1,0.003469782);
   efficiency_new__4->SetBinError(2,0.003587043);
   efficiency_new__4->SetBinError(3,0.003731047);
   efficiency_new__4->SetBinError(4,0.003883801);
   efficiency_new__4->SetBinError(5,0.004042934);
   efficiency_new__4->SetBinError(6,0.004486902);
   efficiency_new__4->SetBinError(7,0.003742914);
   efficiency_new__4->SetBinError(8,0.003595212);
   efficiency_new__4->SetMinimum(0);
   efficiency_new__4->SetMaximum(1.5);
   efficiency_new__4->SetEntries(8);
   efficiency_new__4->SetStats(0);

   efficiency_new__4->SetLineColor(2);
   efficiency_new__4->SetLineWidth(2);
   efficiency_new__4->SetMarkerColor(2);
   efficiency_new__4->SetMarkerStyle(22);
   efficiency_new__4->SetMarkerSize(1.5);



   efficiency_new__4->GetXaxis()->SetTitle("|#eta(#gamma)|");
   efficiency_new__4->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(8,"");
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





   TH1D *oneMinusfout_new__3 = new TH1D("oneMinusfout_new__3","",8,0,8);
   oneMinusfout_new__3->SetBinContent(1,0.8019282);
   oneMinusfout_new__3->SetBinContent(2,0.8020243);
   oneMinusfout_new__3->SetBinContent(3,0.7999796);
   oneMinusfout_new__3->SetBinContent(4,0.8020761);
   oneMinusfout_new__3->SetBinContent(5,0.7987126);
   oneMinusfout_new__3->SetBinContent(6,0.7967265);
   oneMinusfout_new__3->SetBinContent(7,0.7779576);
   oneMinusfout_new__3->SetBinContent(8,0.7973062);
   oneMinusfout_new__3->SetBinError(1,0.003573453);
   oneMinusfout_new__3->SetBinError(2,0.003586845);
   oneMinusfout_new__3->SetBinError(3,0.00365711);
   oneMinusfout_new__3->SetBinError(4,0.00379098);
   oneMinusfout_new__3->SetBinError(5,0.004024432);
   oneMinusfout_new__3->SetBinError(6,0.004189322);
   oneMinusfout_new__3->SetBinError(7,0.003694418);
   oneMinusfout_new__3->SetBinError(8,0.003757557);
   oneMinusfout_new__3->SetEntries(8);
   oneMinusfout_new__3->SetStats(0);
 

   oneMinusfout_new__3->SetLineColor(30);
   oneMinusfout_new__3->SetLineWidth(2);
   oneMinusfout_new__3->SetMarkerColor(30);
   oneMinusfout_new__3->SetMarkerStyle(23);
   oneMinusfout_new__3->SetMarkerSize(1.5);


   oneMinusfout_new__3->GetXaxis()->SetTitle("Reconstruction-level |#eta(#gamma)|");
   oneMinusfout_new__3->GetXaxis()->SetLabelFont(42);
   oneMinusfout_new__3->GetXaxis()->SetLabelSize(0.045);
   oneMinusfout_new__3->GetXaxis()->SetTitleSize(0.05);
   oneMinusfout_new__3->GetXaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__3->GetXaxis()->SetTitleFont(42);
   oneMinusfout_new__3->GetYaxis()->SetTitle("Reconstruction-level |#eta(#gamma)|");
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


   TH1D *oneMinusfout_new__5 = new TH1D("oneMinusfout_new__5","",8,0,8);
   oneMinusfout_new__5->SetBinContent(1,0.8605802);
   oneMinusfout_new__5->SetBinContent(2,0.8701521);
   oneMinusfout_new__5->SetBinContent(3,0.8615439);
   oneMinusfout_new__5->SetBinContent(4,0.8643107);
   oneMinusfout_new__5->SetBinContent(5,0.8593248);
   oneMinusfout_new__5->SetBinContent(6,0.8667294);
   oneMinusfout_new__5->SetBinContent(7,0.8497473);
   oneMinusfout_new__5->SetBinContent(8,0.8575942);
   oneMinusfout_new__5->SetBinError(1,0.01041754);
   oneMinusfout_new__5->SetBinError(2,0.01055963);
   oneMinusfout_new__5->SetBinError(3,0.01063312);
   oneMinusfout_new__5->SetBinError(4,0.01118718);
   oneMinusfout_new__5->SetBinError(5,0.01177534);
   oneMinusfout_new__5->SetBinError(6,0.01234008);
   oneMinusfout_new__5->SetBinError(7,0.01097142);
   oneMinusfout_new__5->SetBinError(8,0.01107973);
   oneMinusfout_new__5->SetEntries(8);
   oneMinusfout_new__5->SetStats(0);

   oneMinusfout_new__5->SetLineColor(46);
   oneMinusfout_new__5->SetLineWidth(2);
   oneMinusfout_new__5->SetMarkerColor(46);
   oneMinusfout_new__5->SetMarkerStyle(23);
   oneMinusfout_new__5->SetMarkerSize(1.5);
   oneMinusfout_new__5->GetXaxis()->SetTitle("Reconstruction-level |#eta(#gamma)|");
   oneMinusfout_new__5->GetXaxis()->SetLabelFont(42);
   oneMinusfout_new__5->GetXaxis()->SetLabelSize(0.045);
   oneMinusfout_new__5->GetXaxis()->SetTitleSize(0.05);
   oneMinusfout_new__5->GetXaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__5->GetXaxis()->SetTitleFont(42);
   oneMinusfout_new__5->GetYaxis()->SetTitle("Reconstruction-level |#eta(#gamma)|");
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
//   TLegend *leg = new TLegend(0.17,0.69,0.8,0.75,NULL,"brNDC");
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



/*
   TLegendEntry *entry=leg->AddEntry("oneMinusfout_new","1 - f_{out}","LP");
   entry->SetLineColor(30);
   entry->SetLineStyle(1);
   entry->SetLineWidth(3);
   entry->SetMarkerColor(30);
   entry->SetMarkerStyle(23);
   entry->SetMarkerSize(2);
   entry->SetTextFont(42);

   entry=leg->AddEntry("efficiency_new","Efficiency","LP");
   entry->SetLineColor(9);
   entry->SetLineStyle(1);
   entry->SetLineWidth(3);
   entry->SetMarkerColor(9);
   entry->SetMarkerStyle(22);
   entry->SetMarkerSize(2);
   entry->SetTextFont(42);
*/

   leg->Draw();
   TText *text = new TText(0,-0.05,"0");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(1,-0.05,"0.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(2,-0.05,"0.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(3,-0.05,"0.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(4,-0.05,"0.8");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(5,-0.05,"1");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(6,-0.05,"1.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(7,-0.05,"1.7");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(8,-0.05,"2.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   c->Modified();
   c->cd();
   c->SetSelected(c);
   c -> SaveAs("ph_eta_NLO_SMEFT.pdf");

}
