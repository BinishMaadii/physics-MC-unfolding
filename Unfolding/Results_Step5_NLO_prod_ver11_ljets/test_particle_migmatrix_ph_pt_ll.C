#include <sstream> 
#include <iomanip>
void test_particle_migmatrix_ph_pt_ll()
{
//=========Macro generated from canvas: c1/c1
//=========  (Tue Sep 21 16:55:04 2021) by ROOT version 6.14/04
   TCanvas *c1 = new TCanvas("c1", "c1",0,0,900,900);
   gStyle->SetOptStat(0);
   gStyle->SetOptTitle(0);
   c1->SetHighLightColor(2);
   c1->Range(-2.142857,-2.666667,12.14286,10.66667);
   c1->SetFillColor(0);
   c1->SetBorderMode(0);
   c1->SetBorderSize(2);
   c1->SetTickx(1);
   c1->SetTicky(1);
   c1->SetLeftMargin(0.15);
   c1->SetRightMargin(0.15);
   c1->SetTopMargin(0.05);
   c1->SetBottomMargin(0.2);
   c1->SetFrameBorderMode(0);
   c1->SetFrameBorderMode(0);
  
  TH2D *_new  = new TH2D("_new", "",10, 0,10,10,0,10);
  auto convertToString = [](double value){
	  std::ostringstream stream;
	  stream << std::fixed << std::setprecision(3)<<value;
	  return stream.str();
  };
   //TH2D *_new = new TH2D("_new","",10,0,10,10,0,10);


   _new->SetBinContent(13,	std::stod(convertToString(0.9757807)));
   _new->SetBinContent(14,	std::stod(convertToString(0.02416014)));
   _new->SetBinContent(25,	std::stod(convertToString(0.03268873)));
   _new->SetBinContent(26,	std::stod(convertToString(0.94037)));
   _new->SetBinContent(27,	std::stod(convertToString(0.02694128)));
   _new->SetBinContent(38,	std::stod(convertToString(0.03577591)));
   _new->SetBinContent(39,	std::stod(convertToString(0.9286573)));
   _new->SetBinContent(40,	std::stod(convertToString(0.03538158)));
   _new->SetBinContent(51,	std::stod(convertToString(0.04318325)));
   _new->SetBinContent(52,	std::stod(convertToString(0.9208427)));
   _new->SetBinContent(53,	std::stod(convertToString(0.03584268)));
   _new->SetBinContent(64,	std::stod(convertToString(0.04859812)));
   _new->SetBinContent(65,	std::stod(convertToString(0.9071902)));
   _new->SetBinContent(66,	std::stod(convertToString(0.04417392)));
   _new->SetBinContent(77,	std::stod(convertToString(0.05552455)));
   _new->SetBinContent(78,	std::stod(convertToString(0.8986133)));
   _new->SetBinContent(79,	std::stod(convertToString(0.04541893)));
   _new->SetBinContent(90,	std::stod(convertToString(0.03296299)));
   _new->SetBinContent(91,	std::stod(convertToString(0.9406063)));
   _new->SetBinContent(92,	std::stod(convertToString(0.02622012)));
   _new->SetBinContent(103,	std::stod(convertToString(0.03028559)));
   _new->SetBinContent(104,	std::stod(convertToString(0.9471417)));
   _new->SetBinContent(105,	std::stod(convertToString(0.02253669)));
   _new->SetBinContent(116,	std::stod(convertToString(0.01807037)));
   _new->SetBinContent(117,	std::stod(convertToString(0.9765773)));
   _new->SetBinContent(129,	std::stod(convertToString(0.01628385)));
   _new->SetBinContent(130,	std::stod(convertToString(0.9837161)));


   /*
   _new->SetBinContent(13,0.9757807);
   _new->SetBinContent(14,0.02416014);
   _new->SetBinContent(25,0.03268873);
   _new->SetBinContent(26,0.94037);
   _new->SetBinContent(27,0.02694128);
   _new->SetBinContent(38,0.03577591);
   _new->SetBinContent(39,0.9286573);
   _new->SetBinContent(40,0.03538158);
   _new->SetBinContent(51,0.04318325);
   _new->SetBinContent(52,0.9208427);
   _new->SetBinContent(53,0.03584268);
   _new->SetBinContent(64,0.04859812);
   _new->SetBinContent(65,0.9071902);
   _new->SetBinContent(66,0.04417392);
   _new->SetBinContent(77,0.05552455);
   _new->SetBinContent(78,0.8986133);
   _new->SetBinContent(79,0.04541893);
   _new->SetBinContent(90,0.03296299);
   _new->SetBinContent(91,0.9406063);
   _new->SetBinContent(92,0.02622012);
   _new->SetBinContent(103,0.03028559);
   _new->SetBinContent(104,0.9471417);
   _new->SetBinContent(105,0.02253669);
   _new->SetBinContent(116,0.01807037);
   _new->SetBinContent(117,0.9765773);
   _new->SetBinContent(129,0.01628385);
   _new->SetBinContent(130,0.9837161);
*/



   _new->SetMinimum(0);
   _new->SetMaximum(1);


   _new->SetEntries(273);
   _new->SetStats(0);
   _new->SetContour(99); // 99 it was 
   _new->SetContourLevel(0,0);
   _new->SetContourLevel(1,0.01010101);
   _new->SetContourLevel(2,0.02020202);
   _new->SetContourLevel(3,0.03030303);
   _new->SetContourLevel(4,0.04040404);
   _new->SetContourLevel(5,0.05050505);
   _new->SetContourLevel(6,0.06060606);
   _new->SetContourLevel(7,0.07070707);
   _new->SetContourLevel(8,0.08080808);
   _new->SetContourLevel(9,0.09090909);
   _new->SetContourLevel(10,0.1010101);
   _new->SetContourLevel(11,0.1111111);
   _new->SetContourLevel(12,0.1212121);
   _new->SetContourLevel(13,0.1313131);
   _new->SetContourLevel(14,0.1414141);
   _new->SetContourLevel(15,0.1515152);
   _new->SetContourLevel(16,0.1616162);
   _new->SetContourLevel(17,0.1717172);
   _new->SetContourLevel(18,0.1818182);
   _new->SetContourLevel(19,0.1919192);
   _new->SetContourLevel(20,0.2020202);
   _new->SetContourLevel(21,0.2121212);
   _new->SetContourLevel(22,0.2222222);
   _new->SetContourLevel(23,0.2323232);
   _new->SetContourLevel(24,0.2424242);
   _new->SetContourLevel(25,0.2525253);
   _new->SetContourLevel(26,0.2626263);
   _new->SetContourLevel(27,0.2727273);
   _new->SetContourLevel(28,0.2828283);
   _new->SetContourLevel(29,0.2929293);
   _new->SetContourLevel(30,0.3030303);
   _new->SetContourLevel(31,0.3131313);
   _new->SetContourLevel(32,0.3232323);
   _new->SetContourLevel(33,0.3333333);
   _new->SetContourLevel(34,0.3434343);
   _new->SetContourLevel(35,0.3535354);
   _new->SetContourLevel(36,0.3636364);
   _new->SetContourLevel(37,0.3737374);
   _new->SetContourLevel(38,0.3838384);
   _new->SetContourLevel(39,0.3939394);
   _new->SetContourLevel(40,0.4040404);
   _new->SetContourLevel(41,0.4141414);
   _new->SetContourLevel(42,0.4242424);
   _new->SetContourLevel(43,0.4343434);
   _new->SetContourLevel(44,0.4444444);
   _new->SetContourLevel(45,0.4545455);
   _new->SetContourLevel(46,0.4646465);
   _new->SetContourLevel(47,0.4747475);
   _new->SetContourLevel(48,0.4848485);
   _new->SetContourLevel(49,0.4949495);
   _new->SetContourLevel(50,0.5050505);
   _new->SetContourLevel(51,0.5151515);
   _new->SetContourLevel(52,0.5252525);
   _new->SetContourLevel(53,0.5353535);
   _new->SetContourLevel(54,0.5454545);
   _new->SetContourLevel(55,0.5555556);
   _new->SetContourLevel(56,0.5656566);
   _new->SetContourLevel(57,0.5757576);
   _new->SetContourLevel(58,0.5858586);
   _new->SetContourLevel(59,0.5959596);
   _new->SetContourLevel(60,0.6060606);
   _new->SetContourLevel(61,0.6161616);
   _new->SetContourLevel(62,0.6262626);
   _new->SetContourLevel(63,0.6363636);
   _new->SetContourLevel(64,0.6464646);
   _new->SetContourLevel(65,0.6565657);
   _new->SetContourLevel(66,0.6666667);
   _new->SetContourLevel(67,0.6767677);
   _new->SetContourLevel(68,0.6868687);
   _new->SetContourLevel(69,0.6969697);
   _new->SetContourLevel(70,0.7070707);
   _new->SetContourLevel(71,0.7171717);
   _new->SetContourLevel(72,0.7272727);
   _new->SetContourLevel(73,0.7373737);
   _new->SetContourLevel(74,0.7474747);
   _new->SetContourLevel(75,0.7575758);
   _new->SetContourLevel(76,0.7676768);
   _new->SetContourLevel(77,0.7777778);
   _new->SetContourLevel(78,0.7878788);
   _new->SetContourLevel(79,0.7979798);
   _new->SetContourLevel(80,0.8080808);
   _new->SetContourLevel(81,0.8181818);
   _new->SetContourLevel(82,0.8282828);
   _new->SetContourLevel(83,0.8383838);
   _new->SetContourLevel(84,0.8484848);
   _new->SetContourLevel(85,0.8585859);
   _new->SetContourLevel(86,0.8686869);
   _new->SetContourLevel(87,0.8787879);
   _new->SetContourLevel(88,0.8888889);
   _new->SetContourLevel(89,0.8989899);
   _new->SetContourLevel(90,0.9090909);
   _new->SetContourLevel(91,0.9191919);
   _new->SetContourLevel(92,0.9292929);
   _new->SetContourLevel(93,0.9393939);
   _new->SetContourLevel(94,0.9494949);
   _new->SetContourLevel(95,0.959596);
   _new->SetContourLevel(96,0.969697);
   _new->SetContourLevel(97,0.979798);
   _new->SetContourLevel(98,0.989899);

/*   
   TPaletteAxis *palette = new TPaletteAxis(10.07143,0,10.71429,10,_new);
   palette->SetLabelColor(1);
   palette->SetLabelFont(42);
   palette->SetLabelOffset(0.005);
   palette->SetLabelSize(0.045); //0.045
   palette->SetTitleOffset(1);
   palette->SetTitleSize(0.05);

   Int_t ci;      // for color index setting
   TColor *color; // for color definition with alpha
   ci = TColor::GetColor("#79c179");
   palette->SetFillColor(ci);
   palette->SetFillStyle(1001);
   _new->GetListOfFunctions()->Add(palette,"br");


*/
   gStyle->SetPalette (kIsland) ; //(kArmy); //(kCoffee) ; // (kAvocado); //(108);
   //TColor::InvertPalette();
   _new->SetLineWidth(2);
   _new->SetMarkerStyle(20);
   _new->GetXaxis()->SetTitle("Reconstruction-level p_{T}(#gamma) [GeV]");
   _new->GetXaxis()->SetBinLabel(1,"");
   _new->GetXaxis()->SetBinLabel(2,"");
   _new->GetXaxis()->SetBinLabel(3,"");
   _new->GetXaxis()->SetBinLabel(4,"");
   _new->GetXaxis()->SetBinLabel(5,"");
   _new->GetXaxis()->SetBinLabel(6,"");
   _new->GetXaxis()->SetBinLabel(7,"");
   _new->GetXaxis()->SetBinLabel(8,"");
   _new->GetXaxis()->SetBinLabel(9,"");
   _new->GetXaxis()->SetBinLabel(10,"");
   _new->GetXaxis()->SetLabelFont(42);
   _new->GetXaxis()->SetTitleOffset(1.2);
   _new->GetXaxis()->SetTitleFont(42);
   _new->GetYaxis()->SetTitle("Particle-level p_{T}(#gamma) [GeV]");
   _new->GetYaxis()->SetBinLabel(1,"");
   _new->GetYaxis()->SetBinLabel(2,"");
   _new->GetYaxis()->SetBinLabel(3,"");
   _new->GetYaxis()->SetBinLabel(4,"");
   _new->GetYaxis()->SetBinLabel(5,"");
   _new->GetYaxis()->SetBinLabel(6,"");
   _new->GetYaxis()->SetBinLabel(7,"");
   _new->GetYaxis()->SetBinLabel(8,"");
   _new->GetYaxis()->SetBinLabel(9,"");
   _new->GetYaxis()->SetBinLabel(10,"");
   _new->GetYaxis()->SetLabelFont(42);
   _new->GetYaxis()->SetTitleOffset(1.5);
   _new->GetYaxis()->SetTitleFont(42);
   _new->GetZaxis()->SetLabelFont(42);
   _new->GetZaxis()->SetLabelSize(0.045);
   _new->GetZaxis()->SetTitleSize(0.05);
   _new->GetZaxis()->SetTitleFont(42);

   _new->SetMarkerSize(1.2);

   _new->Draw("COLZ TEXT");
   TText *text = new TText(0,-0.28,"20");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02); // 0.02
   text->Draw();
   text = new TText(1,-0.28,"35");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(2,-0.28,"50");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(3,-0.28,"65");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(4,-0.28,"80");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(5,-0.28,"95");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(6,-0.28,"110");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(7,-0.28,"140");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(8,-0.28,"180");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(9,-0.28,"300");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(10,-0.28,"500");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,0,"20");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,1,"35");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,2,"50");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,3,"65");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,4,"80");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,5,"95");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,6,"110");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,7,"140");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,8,"180");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,9,"300");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,10,"500");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
/*
   TLatex *   tex = new TLatex(0.18,0.88,"ATLAS");


   tex->SetNDC();
   tex->SetTextFont(72);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();

   tex = new TLatex(0.292,0.88," Simulation Internal");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
*/
   //      tex = new TLatex(0.18,0.825,"#sqrt{s} = 13 TeV");
  TLatex*    tex = new TLatex(0.28,0.825,"ljets");
   tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();

/*
   tex = new TLatex(0.18,0.78,"ljets");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
   */
   c1->Modified();
   c1->cd();
   c1->SetSelected(c1);
}
