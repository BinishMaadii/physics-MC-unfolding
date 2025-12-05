m= []
#for i in range(0, 21):
#    m.append("[\"weight_bTagSF_MV2c10_Continuous_eigenvars_C"+ str(i) + "_Up\"+postfitstring, \"EXP\",     \"UP\", True]," + "\n")
#    m.append("[\"weight_bTagSF_MV2c10_Continuous_eigenvars_C"+ str(i) + "_Down\"+postfitstring, \"EXP\",     \"Down\", True]," + "\n")
for i in range(0, 20):
    m.append("[\"weight_bTagSF_MV2c10_Continuous_eigenvars_Light"+ str(i) + "_Up\"+postfitstring, \"EXP\",     \"UP\", True]," + "\n")
    m.append("[\"weight_bTagSF_MV2c10_Continuous_eigenvars_Light"+ str(i) + "_Down\"+postfitstring, \"EXP\",     \"Down\", True]," + "\n")
file1 = open("file1.txt","a") 
file1.writelines(m)
file1.close()

n= []
#for i in range(0, 21):
#    n.append("\"weight_bTagSF_MV2c10_Continuous_eigenvars_C"+ str(i) + "_Up\"+postfitstring," + "\n")
#    n.append("\"weight_bTagSF_MV2c10_Continuous_eigenvars_C"+ str(i) + "_Down\"+postfitstring," + "\n")
for i in range(0, 20):
    n.append("\"weight_bTagSF_MV2c10_Continuous_eigenvars_Light"+ str(i) + "_Up\"+postfitstring," + "\n")
    n.append("\"weight_bTagSF_MV2c10_Continuous_eigenvars_Light"+ str(i) + "_Down\"+postfitstring," + "\n")
file2 = open("file2.txt","a") 
file2.writelines(n)
file2.close()
