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
   efficiency_new->SetBinContent(1,0.3213164);
   efficiency_new->SetBinContent(2,0.3242335);
   efficiency_new->SetBinContent(3,0.3259947);
   efficiency_new->SetBinContent(4,0.3260648);
   efficiency_new->SetBinContent(5,0.3273982);
   efficiency_new->SetBinContent(6,0.3281217);
   efficiency_new->SetBinContent(7,0.328841);
   efficiency_new->SetBinContent(8,0.3296666);
   efficiency_new->SetBinContent(9,0.3303139);
   efficiency_new->SetBinError(1,0.001908529);
   efficiency_new->SetBinError(2,0.00181734);
   efficiency_new->SetBinError(3,0.001750431);
   efficiency_new->SetBinError(4,0.001692088);
   efficiency_new->SetBinError(5,0.001654438);
   efficiency_new->SetBinError(6,0.001620061);
   efficiency_new->SetBinError(7,0.001591184);
   efficiency_new->SetBinError(8,0.001571293);
   efficiency_new->SetBinError(9,0.000767117);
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
   efficiency_new->Draw("PE HIST");


   TH1D *efficiency_new__2 = new TH1D("efficiency_news__2","",9,0,9);
   efficiency_new__2->SetBinContent(1,0.3429067);
   efficiency_new__2->SetBinContent(2,0.3410642);
   efficiency_new__2->SetBinContent(3,0.3398598);
   efficiency_new__2->SetBinContent(4,0.3378069);
   efficiency_new__2->SetBinContent(5,0.3431461);
   efficiency_new__2->SetBinContent(6,0.350425);
   efficiency_new__2->SetBinContent(7,0.3409603);
   efficiency_new__2->SetBinContent(8,0.3463762);
   efficiency_new__2->SetBinContent(9,0.351668);
   efficiency_new__2->SetBinError(1,0.005439391);
   efficiency_new__2->SetBinError(2,0.005143341);
   efficiency_new__2->SetBinError(3,0.004935602);
   efficiency_new__2->SetBinError(4,0.004739566);
   efficiency_new__2->SetBinError(5,0.004689385);
   efficiency_new__2->SetBinError(6,0.004650389);
   efficiency_new__2->SetBinError(7,0.004493981);
   efficiency_new__2->SetBinError(8,0.004420089);
   efficiency_new__2->SetBinError(9,0.002190081);
   efficiency_new__2->SetMinimum(0);
   efficiency_new__2->SetMaximum(1.5);
   efficiency_new__2->SetEntries(9);
   efficiency_new__2->SetStats(0);


   efficiency_new__2->SetLineColor(2);
   efficiency_new__2->SetLineWidth(2);
   efficiency_new__2->SetMarkerColor(2);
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

/*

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
*/

/*
   efficiency_new__4->SetLineColor(9);
   efficiency_new__4->SetLineWidth(3);
   efficiency_new__4->SetMarkerColor(9);
   efficiency_new__4->SetMarkerStyle(22);
   efficiency_new__4->SetMarkerSize(2);
*/


/*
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
*/


   TH1D *oneMinusfout_new__3 = new TH1D("oneMinusfout_new__3","",9,0,9);
   oneMinusfout_new__3->SetBinContent(1,0.7872372);
   oneMinusfout_new__3->SetBinContent(2,0.7937826);
   oneMinusfout_new__3->SetBinContent(3,0.7913057);
   oneMinusfout_new__3->SetBinContent(4,0.7898057);
   oneMinusfout_new__3->SetBinContent(5,0.7941001);
   oneMinusfout_new__3->SetBinContent(6,0.7937218);
   oneMinusfout_new__3->SetBinContent(7,0.7977817);
   oneMinusfout_new__3->SetBinContent(8,0.7992008);
   oneMinusfout_new__3->SetBinContent(9,0.8028454);
   oneMinusfout_new__3->SetBinError(1,0.005441738);
   oneMinusfout_new__3->SetBinError(2,0.005177876);
   oneMinusfout_new__3->SetBinError(3,0.004940999);
   oneMinusfout_new__3->SetBinError(4,0.004763804);
   oneMinusfout_new__3->SetBinError(5,0.004662843);
   oneMinusfout_new__3->SetBinError(6,0.004553983);
   oneMinusfout_new__3->SetBinError(7,0.004490201);
   oneMinusfout_new__3->SetBinError(8,0.004428438);
   oneMinusfout_new__3->SetBinError(9,0.002170515);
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




   TH1D *oneMinusfout_new__5 = new TH1D("oneMinusfout_new__5","",9,0,9);
   oneMinusfout_new__5->SetBinContent(1,0.8448028);
   oneMinusfout_new__5->SetBinContent(2,0.856915);
   oneMinusfout_new__5->SetBinContent(3,0.8531987);
   oneMinusfout_new__5->SetBinContent(4,0.8488709);
   oneMinusfout_new__5->SetBinContent(5,0.8559734);
   oneMinusfout_new__5->SetBinContent(6,0.8661988);
   oneMinusfout_new__5->SetBinContent(7,0.8547529);
   oneMinusfout_new__5->SetBinContent(8,0.8531173);
   oneMinusfout_new__5->SetBinContent(9,0.8719982);
   oneMinusfout_new__5->SetBinError(1,0.01577471);
   oneMinusfout_new__5->SetBinError(2,0.0151881);
   oneMinusfout_new__5->SetBinError(3,0.01459277);
   oneMinusfout_new__5->SetBinError(4,0.01407083);
   oneMinusfout_new__5->SetBinError(5,0.01372865);
   oneMinusfout_new__5->SetBinError(6,0.01352724);
   oneMinusfout_new__5->SetBinError(7,0.01325304);
   oneMinusfout_new__5->SetBinError(8,0.01277435);
   oneMinusfout_new__5->SetBinError(9,0.00638018);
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
