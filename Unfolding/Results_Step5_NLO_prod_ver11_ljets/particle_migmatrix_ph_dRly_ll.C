#include <iomanip>
#include <sstream>


void particle_migmatrix_ph_dRly_ll()
{
//=========Macro generated from canvas: c1/c1
//=========  (Tue Sep 21 16:55:55 2021) by ROOT version 6.14/04
   TCanvas *c1 = new TCanvas("c1", "c1",0,0,600,600);
   gStyle->SetOptStat(0);
   gStyle->SetOptTitle(0);
   c1->SetHighLightColor(2);
   c1->Range(-1.928571,-2.4,10.92857,9.6);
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
   
   TH2D *_new = new TH2D("_new","",9,0,9,9,0,9);
    auto convertToString = [](double value) {
        std::ostringstream stream;
        stream << std::fixed << std::setprecision(3) << value;
        return stream.str();
    };
    _new->SetBinContent(12, std::stod(convertToString(0.976129)));
    _new->SetBinContent(13, std::stod(convertToString(0.02350206)));
    _new->SetBinContent(23, std::stod(convertToString(0.0222924)));
    _new->SetBinContent(24, std::stod(convertToString(0.9557867)));
    _new->SetBinContent(25, std::stod(convertToString(0.02162544)));
    _new->SetBinContent(35, std::stod(convertToString(0.02005409)));
    _new->SetBinContent(36, std::stod(convertToString(0.9589018)));
    _new->SetBinContent(37, std::stod(convertToString(0.02089934)));
    _new->SetBinContent(47, std::stod(convertToString(0.01749927)));
    _new->SetBinContent(48, std::stod(convertToString(0.9619958)));
    _new->SetBinContent(49, std::stod(convertToString(0.02035233)));
    _new->SetBinContent(59, std::stod(convertToString(0.01826279)));
    _new->SetBinContent(60, std::stod(convertToString(0.9632274)));
    _new->SetBinContent(61, std::stod(convertToString(0.01824993)));
    _new->SetBinContent(71, std::stod(convertToString(0.01638646)));
    _new->SetBinContent(72, std::stod(convertToString(0.9679898)));
    _new->SetBinContent(73, std::stod(convertToString(0.01550904)));
    _new->SetBinContent(83, std::stod(convertToString(0.01526311)));
    _new->SetBinContent(84, std::stod(convertToString(0.967662)));
    _new->SetBinContent(85, std::stod(convertToString(0.01684833)));
    _new->SetBinContent(95, std::stod(convertToString(0.01558023)));
    _new->SetBinContent(96, std::stod(convertToString(0.9696047)));
    _new->SetBinContent(97, std::stod(convertToString(0.01470105)));
    _new->SetBinContent(108, std::stod(convertToString(0.996139)));

   /*

   _new->SetBinContent(12,0.976129);
   _new->SetBinContent(13,0.02350206);
   _new->SetBinContent(23,0.0222924);
   _new->SetBinContent(24,0.9557867);
   _new->SetBinContent(25,0.02162544);
   _new->SetBinContent(35,0.02005409);
   _new->SetBinContent(36,0.9589018);
   _new->SetBinContent(37,0.02089934);
   _new->SetBinContent(47,0.01749927);
   _new->SetBinContent(48,0.9619958);
   _new->SetBinContent(49,0.02035233);
   _new->SetBinContent(59,0.01826279);
   _new->SetBinContent(60,0.9632274);
   _new->SetBinContent(61,0.01824993);
   _new->SetBinContent(71,0.01638646);
   _new->SetBinContent(72,0.9679898);
   _new->SetBinContent(73,0.01550904);
   _new->SetBinContent(83,0.01526311);
   _new->SetBinContent(84,0.967662);
   _new->SetBinContent(85,0.01684833);
   _new->SetBinContent(95,0.01558023);
   _new->SetBinContent(96,0.9696047);
   _new->SetBinContent(97,0.01470105);
   _new->SetBinContent(108,0.996139);
*/



   _new->SetMinimum(0);
   _new->SetMaximum(1);
   _new->SetEntries(219);
   _new->SetStats(0);
   _new->SetContour(99); // by default it was 99 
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
   
   TPaletteAxis *palette = new TPaletteAxis(9.064286,0,9.642857,9,_new);
   palette->SetLabelColor(1);
   palette->SetLabelFont(42);
   palette->SetLabelOffset(0.005);
   palette->SetLabelSize(0.045);
   palette->SetTitleOffset(1);
   palette->SetTitleSize(0.05);



   Int_t ci;      // for color index setting
   TColor *color; // for color definition with alpha
   ci = TColor::GetColor(kGreen); //  ("#28FF28");  // ("#79c179");
   palette->SetFillColor(ci);
   palette->SetFillStyle(1001);
   _new->GetListOfFunctions()->Add(palette,"br");


   _new->SetLineWidth(2);
   _new->SetMarkerStyle(20);
   _new->GetXaxis()->SetTitle("Reconstruction-level #DeltaR(#gamma,#it{l})");
   _new->GetXaxis()->SetBinLabel(1,"");
   _new->GetXaxis()->SetBinLabel(2,"");
   _new->GetXaxis()->SetBinLabel(3,"");
   _new->GetXaxis()->SetBinLabel(4,"");
   _new->GetXaxis()->SetBinLabel(5,"");
   _new->GetXaxis()->SetBinLabel(6,"");
   _new->GetXaxis()->SetBinLabel(7,"");
   _new->GetXaxis()->SetBinLabel(8,"");
   _new->GetXaxis()->SetBinLabel(9,"");
   _new->GetXaxis()->SetLabelFont(42);
   _new->GetXaxis()->SetTitleOffset(1.2);
   _new->GetXaxis()->SetTitleFont(42);
   _new->GetYaxis()->SetTitle("Particle-level #DeltaR(#gamma,#it{l})");
   _new->GetYaxis()->SetBinLabel(1,"");
   _new->GetYaxis()->SetBinLabel(2,"");
   _new->GetYaxis()->SetBinLabel(3,"");
   _new->GetYaxis()->SetBinLabel(4,"");
   _new->GetYaxis()->SetBinLabel(5,"");
   _new->GetYaxis()->SetBinLabel(6,"");
   _new->GetYaxis()->SetBinLabel(7,"");
   _new->GetYaxis()->SetBinLabel(8,"");
   _new->GetYaxis()->SetBinLabel(9,"");
   _new->GetYaxis()->SetLabelFont(42);
   _new->GetYaxis()->SetTitleOffset(1.5);
   _new->GetYaxis()->SetTitleFont(42);
   _new->GetZaxis()->SetLabelFont(42);
   _new->GetZaxis()->SetLabelSize(0.045);
   _new->GetZaxis()->SetTitleSize(0.05);
   _new->GetZaxis()->SetTitleFont(42);

/*
   // Set the Z-axis properties
_new->GetZaxis()->SetLabelColor(kRed); // Set the color of the Z-axis labels
_new->GetZaxis()->SetTitleColor(kBlue); // Set the color of the Z-axis title
_new->GetZaxis()->SetLabelSize(0.045); // Set the size of the Z-axis labels
_new->GetZaxis()->SetTitleSize(0.05); // Set the size of the Z-axis title
_new->GetZaxis()->SetTitle("Z-axis Title"); // Set the title of the Z-axis
_new->SetMinimum(0.0); // Set the minimum value of the Z-axis
_new->SetMaximum(1.0); // Set the maximum value of the Z-axis
_new->SetContour(100); // Set the number of contour levels (default is 20)
*/

   _new->Draw("COLZ TEXT");


   TText *text = new TText(0,-0.28,"1");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(1,-0.28,"1.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(2,-0.28,"1.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(3,-0.28,"1.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(4,-0.28,"1.8");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(5,-0.28,"2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(6,-0.28,"2.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(7,-0.28,"2.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(8,-0.28,"2.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(9,-0.28,"6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,0,"1");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,1,"1.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,2,"1.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,3,"1.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,4,"1.8");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,5,"2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,6,"2.2");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,7,"2.4");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,8,"2.6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
   text = new TText(-0.5,9,"6");
   text->SetTextAlign(22);
   text->SetTextFont(42);
   text->SetTextSize(0.02);
   text->Draw();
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
      tex = new TLatex(0.18,0.825,"#sqrt{s} = 13 TeV");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
      tex = new TLatex(0.18,0.78,"ljets");
tex->SetNDC();
   tex->SetTextFont(42);
   tex->SetTextSize(0.04);
   tex->SetLineWidth(2);
   tex->Draw();
   c1->Modified();
   c1->cd();
   c1->SetSelected(c1);
}
