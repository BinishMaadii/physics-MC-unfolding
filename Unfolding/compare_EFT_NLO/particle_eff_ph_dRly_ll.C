void particle_eff_ph_dRly_ll()
{
//=========Macro generated from canvas: c/c
//=========  (Mon Jan 11 07:28:33 2021) by ROOT version 6.14/04
   TCanvas *c = new TCanvas("c", "c",0,0,600,600);
   gStyle->SetOptStat(0);
   gStyle->SetOptTitle(0);
   c->SetHighLightColor(2);
   c->Range(-1.555556,-0.4,9.555556,1.6);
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

   TH1D *efficiency_new = new TH1D("efficiency_new","",9,0,9);
   efficiency_new->SetBinContent(1,0.3990356);
   efficiency_new->SetBinContent(2,0.3958274);
   efficiency_new->SetBinContent(3,0.395788);
   efficiency_new->SetBinContent(4,0.402961);
   efficiency_new->SetBinContent(5,0.3948952);
   efficiency_new->SetBinContent(6,0.4014838);
   efficiency_new->SetBinContent(7,0.4004466);
   efficiency_new->SetBinContent(8,0.4051707);
   efficiency_new->SetBinContent(9,0.4052579);
   efficiency_new->SetBinError(1,0.00521355);
   efficiency_new->SetBinError(2,0.004916764);
   efficiency_new->SetBinError(3,0.004730046);
   efficiency_new->SetBinError(4,0.004549966);
   efficiency_new->SetBinError(5,0.004415114);
   efficiency_new->SetBinError(6,0.004321014);
   efficiency_new->SetBinError(7,0.004228115);
   efficiency_new->SetBinError(8,0.004225707);
   efficiency_new->SetBinError(9,0.002026628);
   efficiency_new->SetMinimum(0);
   efficiency_new->SetMaximum(1.5);
   efficiency_new->SetEntries(9);
   efficiency_new->SetStats(0);

   efficiency_new->SetLineColor(9);
   efficiency_new->SetLineWidth(3);
   efficiency_new->SetMarkerColor(9);
   efficiency_new->SetMarkerStyle(22);
   efficiency_new->SetMarkerSize(2);
   
/*
   efficiency_new__1->SetLineColor(9);
   efficiency_new__1->SetLineWidth(3);
   efficiency_new__1->SetMarkerColor(9);
   efficiency_new__1->SetMarkerStyle(22);
   efficiency_new__1->SetMarkerSize(2);
*/
   efficiency_new->SetLineColor(9);
   efficiency_new->SetLineWidth(2);
   efficiency_new->SetMarkerColor(9);
   efficiency_new->SetMarkerStyle(22);
   efficiency_new->SetMarkerSize(1.5);

   efficiency_new->GetXaxis()->SetTitle("#DeltaR(#gamma,#it{l})_{min}");
   efficiency_new->GetXaxis()->SetBinLabel(1,"");
   efficiency_new->GetXaxis()->SetBinLabel(2,"");
   efficiency_new->GetXaxis()->SetBinLabel(3,"");
   efficiency_new->GetXaxis()->SetBinLabel(4,"");
   efficiency_new->GetXaxis()->SetBinLabel(5,"");
   efficiency_new->GetXaxis()->SetBinLabel(6,"");
   efficiency_new->GetXaxis()->SetBinLabel(7,"");
   efficiency_new->GetXaxis()->SetBinLabel(8,"");
   efficiency_new->GetXaxis()->SetBinLabel(9,"");
   efficiency_new->GetXaxis()->SetLabelFont(42);
   efficiency_new->GetXaxis()->SetTitleOffset(1.25);
   efficiency_new->GetXaxis()->SetTitleFont(42);
   efficiency_new->GetYaxis()->SetTitle("Correction");
   efficiency_new->GetYaxis()->SetLabelFont(42);
   efficiency_new->GetYaxis()->SetTitleOffset(1.3);
   efficiency_new->GetYaxis()->SetTitleFont(42);
   efficiency_new->GetZaxis()->SetLabelFont(42);
   efficiency_new->GetZaxis()->SetLabelSize(0.045);
   efficiency_new->GetZaxis()->SetTitleSize(0.05);
   efficiency_new->GetZaxis()->SetTitleFont(42);
   efficiency_new->Draw("");


   TH1D *efficiency_new__2 = new TH1D("efficiency_new__2","",9,0,9);
   efficiency_new__2->SetBinContent(1,0.3990356);
   efficiency_new__2->SetBinContent(2,0.3958274);
   efficiency_new__2->SetBinContent(3,0.395788);
   efficiency_new__2->SetBinContent(4,0.402961);
   efficiency_new__2->SetBinContent(5,0.3948952);
   efficiency_new__2->SetBinContent(6,0.4014838);
   efficiency_new__2->SetBinContent(7,0.4004466);
   efficiency_new__2->SetBinContent(8,0.4051707);
   efficiency_new__2->SetBinContent(9,0.4052579);
   efficiency_new__2->SetBinError(1,0.00521355);
   efficiency_new__2->SetBinError(2,0.004916764);
   efficiency_new__2->SetBinError(3,0.004730046);
   efficiency_new__2->SetBinError(4,0.004549966);
   efficiency_new__2->SetBinError(5,0.004415114);
   efficiency_new__2->SetBinError(6,0.004321014);
   efficiency_new__2->SetBinError(7,0.004228115);
   efficiency_new__2->SetBinError(8,0.004225707);
   efficiency_new__2->SetBinError(9,0.002026628);
   efficiency_new__2->SetMinimum(0);
   efficiency_new__2->SetMaximum(1.5);
   efficiency_new__2->SetEntries(9);
   efficiency_new__2->SetStats(0);

   efficiency_new__2->SetLineColor(9);
   efficiency_new__2->SetLineWidth(2);
   efficiency_new__2->SetMarkerColor(9);
   efficiency_new__2->SetMarkerStyle(22);
   efficiency_new__2->SetMarkerSize(1.5);

/*
   efficiency_new__2->SetLineColor(9);
   efficiency_new__2->SetLineWidth(3);
   efficiency_new__2->SetMarkerColor(9);
   efficiency_new__2->SetMarkerStyle(22);
   efficiency_new__2->SetMarkerSize(2);
*/


   efficiency_new__2->GetXaxis()->SetTitle("#DeltaR(#gamma,#it{l})_{min}");
   efficiency_new__2->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(8,"");
   efficiency_new__2->GetXaxis()->SetBinLabel(9,"");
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
   efficiency_new__2->Draw("PE HIST SAME");



   TH1D *efficiency_new__4 = new TH1D("efficiency_new__4","",9,0,9);
   efficiency_new__4->SetBinContent(1,0.4274061);
   efficiency_new__4->SetBinContent(2,0.4273365);
   efficiency_new__4->SetBinContent(3,0.4172199);
   efficiency_new__4->SetBinContent(4,0.3889131);
   efficiency_new__4->SetBinContent(5,0.4266774);
   efficiency_new__4->SetBinContent(6,0.4104067);
   efficiency_new__4->SetBinContent(7,0.4053049);
   efficiency_new__4->SetBinContent(8,0.4235042);
   efficiency_new__4->SetBinContent(9,0.4228676);
   efficiency_new__4->SetBinError(1,0.01433365);
   efficiency_new__4->SetBinError(2,0.01358445);
   efficiency_new__4->SetBinError(3,0.01334825);
   efficiency_new__4->SetBinError(4,0.01225996);
   efficiency_new__4->SetBinError(5,0.01240676);
   efficiency_new__4->SetBinError(6,0.01241486);
   efficiency_new__4->SetBinError(7,0.01189534);
   efficiency_new__4->SetBinError(8,0.01190339);
   efficiency_new__4->SetBinError(9,0.005673921);
   efficiency_new__4->SetMinimum(0);
   efficiency_new__4->SetMaximum(1.5);
   efficiency_new__4->SetEntries(9);
   efficiency_new__4->SetStats(0);



   efficiency_new__4->SetLineColor(2);
   efficiency_new__4->SetLineWidth(2);
   efficiency_new__4->SetMarkerColor(2);
   efficiency_new__4->SetMarkerStyle(22);
   efficiency_new__4->SetMarkerSize(1.5);


/*
   efficiency_new__4->SetLineColor(9);
   efficiency_new__4->SetLineWidth(3);
   efficiency_new__4->SetMarkerColor(9);
   efficiency_new__4->SetMarkerStyle(22);
   efficiency_new__4->SetMarkerSize(2);
*/

   efficiency_new__4->GetXaxis()->SetTitle("#DeltaR(#gamma,#it{l})_{min}");
   efficiency_new__4->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(8,"");
   efficiency_new__4->GetXaxis()->SetBinLabel(9,"");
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


   TH1D *oneMinusfout_new__3 = new TH1D("oneMinusfout_new__3","",9,0,9);
   oneMinusfout_new__3->SetBinContent(1,0.7903545);
   oneMinusfout_new__3->SetBinContent(2,0.7837241);
   oneMinusfout_new__3->SetBinContent(3,0.7823508);
   oneMinusfout_new__3->SetBinContent(4,0.7884838);
   oneMinusfout_new__3->SetBinContent(5,0.7933471);
   oneMinusfout_new__3->SetBinContent(6,0.7933264);
   oneMinusfout_new__3->SetBinContent(7,0.7968954);
   oneMinusfout_new__3->SetBinContent(8,0.7980973);
   oneMinusfout_new__3->SetBinContent(9,0.7995398);
   oneMinusfout_new__3->SetBinError(1,0.01198825);
   oneMinusfout_new__3->SetBinError(2,0.01132526);
   oneMinusfout_new__3->SetBinError(3,0.01087724);
   oneMinusfout_new__3->SetBinError(4,0.01037556);
   oneMinusfout_new__3->SetBinError(5,0.01035143);
   oneMinusfout_new__3->SetBinError(6,0.009948247);
   oneMinusfout_new__3->SetBinError(7,0.009843719);
   oneMinusfout_new__3->SetBinError(8,0.009648864);
   oneMinusfout_new__3->SetBinError(9,0.004653209);
   oneMinusfout_new__3->SetEntries(9);
   oneMinusfout_new__3->SetStats(0);

   
/*
   oneMinusfout_new__3->SetLineColor(30);
   oneMinusfout_new__3->SetLineWidth(3);
   oneMinusfout_new__3->SetMarkerColor(30);
   oneMinusfout_new__3->SetMarkerStyle(23);
   oneMinusfout_new__3->SetMarkerSize(2);
*/
   oneMinusfout_new__3->SetLineColor(30);
   oneMinusfout_new__3->SetLineWidth(2);
   oneMinusfout_new__3->SetMarkerColor(30);
   oneMinusfout_new__3->SetMarkerStyle(23);
   oneMinusfout_new__3->SetMarkerSize(1.5);


   oneMinusfout_new__3->GetXaxis()->SetTitle("Reconstruction-level #DeltaR(#gamma,l)_{min}");
   oneMinusfout_new__3->GetXaxis()->SetLabelFont(42);
   oneMinusfout_new__3->GetXaxis()->SetLabelSize(0.045);
   oneMinusfout_new__3->GetXaxis()->SetTitleSize(0.05);
   oneMinusfout_new__3->GetXaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__3->GetXaxis()->SetTitleFont(42);
   oneMinusfout_new__3->GetYaxis()->SetTitle("Reconstruction-level #DeltaR(#gamma,l)_{min}");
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



   TH1D *oneMinusfout_new__5 = new TH1D("oneMinusfout_news__5","",9,0,9);
   oneMinusfout_new__5->SetBinContent(1,0.8483731);
   oneMinusfout_new__5->SetBinContent(2,0.8608046);
   oneMinusfout_new__5->SetBinContent(3,0.8641347);
   oneMinusfout_new__5->SetBinContent(4,0.8316802);
   oneMinusfout_new__5->SetBinContent(5,0.8759066);
   oneMinusfout_new__5->SetBinContent(6,0.8392796);
   oneMinusfout_new__5->SetBinContent(7,0.8396928);
   oneMinusfout_new__5->SetBinContent(8,0.856585);
   oneMinusfout_new__5->SetBinContent(9,0.8607009);
   oneMinusfout_new__5->SetBinError(1,0.03363067);
   oneMinusfout_new__5->SetBinError(2,0.03188617);
   oneMinusfout_new__5->SetBinError(3,0.03238985);
   oneMinusfout_new__5->SetBinError(4,0.03131751);
   oneMinusfout_new__5->SetBinError(5,0.0302325);
   oneMinusfout_new__5->SetBinError(6,0.03019511);
   oneMinusfout_new__5->SetBinError(7,0.02925146);
   oneMinusfout_new__5->SetBinError(8,0.02827114);
   oneMinusfout_new__5->SetBinError(9,0.01355433);
   oneMinusfout_new__5->SetEntries(9);
   oneMinusfout_new__5->SetStats(0);
   oneMinusfout_new__5->SetLineColor(46);
   oneMinusfout_new__5->SetLineWidth(2);
   oneMinusfout_new__5->SetMarkerColor(46);
   oneMinusfout_new__5->SetMarkerStyle(23);
   oneMinusfout_new__5->SetMarkerSize(1.5);
   oneMinusfout_new__5->GetXaxis()->SetTitle("Reconstruction-level #DeltaR(#gamma,l)_{min}");
   oneMinusfout_new__5->GetXaxis()->SetLabelFont(42);
   oneMinusfout_new__5->GetXaxis()->SetLabelSize(0.045);
   oneMinusfout_new__5->GetXaxis()->SetTitleSize(0.05);
   oneMinusfout_new__5->GetXaxis()->SetTitleOffset(1.5);
   oneMinusfout_new__5->GetXaxis()->SetTitleFont(42);
   oneMinusfout_new__5->GetYaxis()->SetTitle("Reconstruction-level #DeltaR(#gamma,l)_{min}");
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


/*
   oneMinusfout_new__5->SetLineColor(30);
   oneMinusfout_new__5->SetLineWidth(3);
   oneMinusfout_new__5->SetMarkerColor(30);
   oneMinusfout_new__5->SetMarkerStyle(23);
   oneMinusfout_new__5->SetMarkerSize(2);
*/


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
   TText *text = new TText(0,-0.05,"1");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(1,-0.05,"1.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(2,-0.05,"1.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(3,-0.05,"1.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(4,-0.05,"1.8");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(5,-0.05,"2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(6,-0.05,"2.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(7,-0.05,"2.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(8,-0.05,"2.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   text = new TText(9,-0.05,"6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.03);
   text->Draw();
   c->Modified();
   c->cd();
   c->SetSelected(c);
   c -> SaveAs("ph_dRly_NLO_SMEFT.pdf");

}
