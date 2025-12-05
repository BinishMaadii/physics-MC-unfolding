void particle_eff_ph_pt_ll()
{
//=========Macro generated from canvas: c/c
//=========  (Mon Jan 11 12:19:10 2021) by ROOT version 6.14/04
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
   
   TH1D *efficiency_new__1 = new TH1D("efficiency_new__1","",12,0,12);
   efficiency_new__1->SetBinContent(1,0.2254577);
   efficiency_new__1->SetBinContent(2,0.2664581);
   efficiency_new__1->SetBinContent(3,0.2830844);
   efficiency_new__1->SetBinContent(4,0.300355);
   efficiency_new__1->SetBinContent(5,0.3131675);
   efficiency_new__1->SetBinContent(6,0.3257698);
   efficiency_new__1->SetBinContent(7,0.343029);
   efficiency_new__1->SetBinContent(8,0.3601402);
   efficiency_new__1->SetBinContent(9,0.3787509);
   efficiency_new__1->SetBinContent(10,0.4063025);
   efficiency_new__1->SetBinContent(11,0.429879);
   efficiency_new__1->SetBinContent(12,0.4590444);
   efficiency_new__1->SetBinError(1,0.001072);
   efficiency_new__1->SetBinError(2,0.001317578);
   efficiency_new__1->SetBinError(3,0.001502481);
   efficiency_new__1->SetBinError(4,0.001697876);
   efficiency_new__1->SetBinError(5,0.001618287);
   efficiency_new__1->SetBinError(6,0.001726419);
   efficiency_new__1->SetBinError(7,0.001500468);
   efficiency_new__1->SetBinError(8,0.001818599);
   efficiency_new__1->SetBinError(9,0.001382123);
   efficiency_new__1->SetBinError(10,0.00204678);
   efficiency_new__1->SetBinError(11,0.002222487);
   efficiency_new__1->SetBinError(12,0.004229376);
   efficiency_new__1->SetMinimum(0);
   efficiency_new__1->SetMaximum(1.5);
   efficiency_new__1->SetEntries(12);
   efficiency_new__1->SetStats(0);

   efficiency_new__1->SetLineColor(9);
   efficiency_new__1->SetLineWidth(2);
   efficiency_new__1->SetMarkerColor(9);
   efficiency_new__1->SetMarkerStyle(22);
   efficiency_new__1->SetMarkerSize(1.5);


/*
   efficiency_new__1->SetLineColor(9);
   efficiency_new__1->SetLineWidth(3);
   efficiency_new__1->SetMarkerColor(9);
   efficiency_new__1->SetMarkerStyle(22);
   efficiency_new__1->SetMarkerSize(2);
*/

   efficiency_new__1->GetXaxis()->SetTitle("p_{T}(#gamma) [GeV]");
   efficiency_new__1->GetXaxis()->SetBinLabel(1,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(2,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(3,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(4,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(5,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(6,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(7,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(8,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(9,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(10,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(11,"");
   efficiency_new__1->GetXaxis()->SetBinLabel(12,"");
   efficiency_new__1->GetXaxis()->SetLabelFont(42);
   efficiency_new__1->GetXaxis()->SetTitleOffset(1.25);
   efficiency_new__1->GetXaxis()->SetTitleFont(42);
   efficiency_new__1->GetYaxis()->SetTitle("Correction");
   efficiency_new__1->GetYaxis()->SetLabelFont(42);
   efficiency_new__1->GetYaxis()->SetTitleOffset(1.3);
   efficiency_new__1->GetYaxis()->SetTitleFont(42);
   efficiency_new__1->GetZaxis()->SetLabelFont(42);
   efficiency_new__1->GetZaxis()->SetLabelSize(0.045);
   efficiency_new__1->GetZaxis()->SetTitleSize(0.05);
   efficiency_new__1->GetZaxis()->SetTitleFont(42);
   efficiency_new__1->Draw("");
   
   TH1D *efficiency_new__2 = new TH1D("efficiency_new__2","",12,0,12);
   efficiency_new__2->SetBinContent(1,0.2254577);
   efficiency_new__2->SetBinContent(2,0.2664581);
   efficiency_new__2->SetBinContent(3,0.2830844);
   efficiency_new__2->SetBinContent(4,0.300355);
   efficiency_new__2->SetBinContent(5,0.3131675);
   efficiency_new__2->SetBinContent(6,0.3257698);
   efficiency_new__2->SetBinContent(7,0.343029);
   efficiency_new__2->SetBinContent(8,0.3601402);
   efficiency_new__2->SetBinContent(9,0.3787509);
   efficiency_new__2->SetBinContent(10,0.4063025);
   efficiency_new__2->SetBinContent(11,0.429879);
   efficiency_new__2->SetBinContent(12,0.4590444);
   efficiency_new__2->SetBinError(1,0.001072);
   efficiency_new__2->SetBinError(2,0.001317578);
   efficiency_new__2->SetBinError(3,0.001502481);
   efficiency_new__2->SetBinError(4,0.001697876);
   efficiency_new__2->SetBinError(5,0.001618287);
   efficiency_new__2->SetBinError(6,0.001726419);
   efficiency_new__2->SetBinError(7,0.001500468);
   efficiency_new__2->SetBinError(8,0.001818599);
   efficiency_new__2->SetBinError(9,0.001382123);
   efficiency_new__2->SetBinError(10,0.00204678);
   efficiency_new__2->SetBinError(11,0.002222487);
   efficiency_new__2->SetBinError(12,0.004229376);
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
   efficiency_new__2->Draw("PE HIST SAME");

   TH1D *efficiency_new__4 = new TH1D("efficiency_news__4","",12,0,12);
   efficiency_new__4->SetBinContent(1,0.2459243);
   efficiency_new__4->SetBinContent(2,0.2851987);
   efficiency_new__4->SetBinContent(3,0.3025721);
   efficiency_new__4->SetBinContent(4,0.324926);
   efficiency_new__4->SetBinContent(5,0.3301529);
   efficiency_new__4->SetBinContent(6,0.34382);
   efficiency_new__4->SetBinContent(7,0.3564053);
   efficiency_new__4->SetBinContent(8,0.3781385);
   efficiency_new__4->SetBinContent(9,0.3963395);
   efficiency_new__4->SetBinContent(10,0.4166485);
   efficiency_new__4->SetBinContent(11,0.4432153);
   efficiency_new__4->SetBinContent(12,0.4712482);
   efficiency_new__4->SetBinError(1,0.003173499);
   efficiency_new__4->SetBinError(2,0.003791975);
   efficiency_new__4->SetBinError(3,0.004308844);
   efficiency_new__4->SetBinError(4,0.004858469);
   efficiency_new__4->SetBinError(5,0.004623671);
   efficiency_new__4->SetBinError(6,0.004905653);
   efficiency_new__4->SetBinError(7,0.004199872);
   efficiency_new__4->SetBinError(8,0.005141306);
   efficiency_new__4->SetBinError(9,0.003891111);
   efficiency_new__4->SetBinError(10,0.005672427);
   efficiency_new__4->SetBinError(11,0.00620137);
   efficiency_new__4->SetBinError(12,0.01178621);
   efficiency_new__4->SetMinimum(0);
   efficiency_new__4->SetMaximum(1.5);
   efficiency_new__4->SetEntries(12);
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
   efficiency_new__4->GetZaxis()->SetLabelFont(42);
   efficiency_new__4->GetZaxis()->SetLabelSize(0.045);
   efficiency_new__4->GetZaxis()->SetTitleSize(0.05);
   efficiency_new__4->GetZaxis()->SetTitleFont(42);
   efficiency_new__4->Draw("PE HIST SAME");

   
   TH1D *oneMinusfout_new__3 = new TH1D("oneMinusfout_new__3","",12,0,12);
   oneMinusfout_new__3->SetBinContent(1,0.7454317);
   oneMinusfout_new__3->SetBinContent(2,0.8104256);
   oneMinusfout_new__3->SetBinContent(3,0.8181166);
   oneMinusfout_new__3->SetBinContent(4,0.8215403);
   oneMinusfout_new__3->SetBinContent(5,0.8229137);
   oneMinusfout_new__3->SetBinContent(6,0.82415);
   oneMinusfout_new__3->SetBinContent(7,0.8285219);
   oneMinusfout_new__3->SetBinContent(8,0.8327424);
   oneMinusfout_new__3->SetBinContent(9,0.8341882);
   oneMinusfout_new__3->SetBinContent(10,0.8432266);
   oneMinusfout_new__3->SetBinContent(11,0.8485592);
   oneMinusfout_new__3->SetBinContent(12,0.8563832);
   oneMinusfout_new__3->SetBinError(1,0.004263434);
   oneMinusfout_new__3->SetBinError(2,0.004796094);
   oneMinusfout_new__3->SetBinError(3,0.005165306);
   oneMinusfout_new__3->SetBinError(4,0.005496393);
   oneMinusfout_new__3->SetBinError(5,0.005000209);
   oneMinusfout_new__3->SetBinError(6,0.005119961);
   oneMinusfout_new__3->SetBinError(7,0.004225033);
   oneMinusfout_new__3->SetBinError(8,0.004871849);
   oneMinusfout_new__3->SetBinError(9,0.003509958);
   oneMinusfout_new__3->SetBinError(10,0.004860064);
   oneMinusfout_new__3->SetBinError(11,0.004983526);
   oneMinusfout_new__3->SetBinError(12,0.008888358);
   oneMinusfout_new__3->SetEntries(12);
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


   TH1D *oneMinusfout_new__5 = new TH1D("oneMinusfout_news__5","",12,0,12);
   oneMinusfout_new__5->SetBinContent(1,0.8196115);
   oneMinusfout_new__5->SetBinContent(2,0.8843902);
   oneMinusfout_new__5->SetBinContent(3,0.8820256);
   oneMinusfout_new__5->SetBinContent(4,0.8894969);
   oneMinusfout_new__5->SetBinContent(5,0.896219);
   oneMinusfout_new__5->SetBinContent(6,0.8857297);
   oneMinusfout_new__5->SetBinContent(7,0.8966969);
   oneMinusfout_new__5->SetBinContent(8,0.8943546);
   oneMinusfout_new__5->SetBinContent(9,0.9008147);
   oneMinusfout_new__5->SetBinContent(10,0.9011398);
   oneMinusfout_new__5->SetBinContent(11,0.9181045);
   oneMinusfout_new__5->SetBinContent(12,0.919784);
   oneMinusfout_new__5->SetBinError(1,0.01313214);
   oneMinusfout_new__5->SetBinError(2,0.0144089);
   oneMinusfout_new__5->SetBinError(3,0.0151967);
   oneMinusfout_new__5->SetBinError(4,0.01598326);
   oneMinusfout_new__5->SetBinError(5,0.01488516);
   oneMinusfout_new__5->SetBinError(6,0.01500234);
   oneMinusfout_new__5->SetBinError(7,0.01247474);
   oneMinusfout_new__5->SetBinError(8,0.01408664);
   oneMinusfout_new__5->SetBinError(9,0.01028024);
   oneMinusfout_new__5->SetBinError(10,0.01411576);
   oneMinusfout_new__5->SetBinError(11,0.01462791);
   oneMinusfout_new__5->SetBinError(12,0.02609563);
   oneMinusfout_new__5->SetEntries(12);
   oneMinusfout_new__5->SetStats(0);

   oneMinusfout_new__5->SetLineColor(46);
   oneMinusfout_new__5->SetLineWidth(2);
   oneMinusfout_new__5->SetMarkerColor(46);
   oneMinusfout_new__5->SetMarkerStyle(23);
   oneMinusfout_new__5->SetMarkerSize(1.5);



/*
   oneMinusfout_new__5->SetLineColor(30);
   oneMinusfout_new__5->SetLineWidth(3);
   oneMinusfout_new__5->SetMarkerColor(30);
   oneMinusfout_new__5->SetMarkerStyle(23);
   oneMinusfout_new__5->SetMarkerSize(2);
*/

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
   TLegend *leg = new TLegend(0.17,0.69,0.8,0.75,NULL,"brNDC");
   leg->SetTextSize(0.04);
   leg->SetLineColor(0);
   leg->SetLineStyle(1);
   leg->SetLineWidth(1);
   leg->SetFillColor(0);
   leg->SetFillStyle(1001);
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
