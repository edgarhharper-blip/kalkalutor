import time
def comp(regnetall,regnetegn):
   tal=0
   svar=0
   liste=[]
   while tal != len(regnetall):
      liste.append(str(regnetall[tal]))
      if tal < len(regnetegn):
         liste.append(str(regnetegn[tal]))
               
      tal=tal+1
   liste="".join(liste)
   svar = eval(liste)
   return svar
print("dette er kalkulatoren men enda bedre!!!!")
time.sleep(1)
print("skriv inn regnestykket ditt og stopp med ","=")
time.sleep(1)
print("regnetegn som du kan bruke: + , - , *, **")
last_regnetegn=""
hist=[]
regnetegn_liste=[]
regnetall_liste=[]
while last_regnetegn != "=":
   time.sleep(0.5)
   regnetall_inp=input("tall:")
   if regnetall_inp == "h":
      print(hist)
   else:
      regnetall_liste.append(regnetall_inp)
      hist.append(regnetall_inp)
      regnetegn_inp=str(input("regnetegn eller = for å avslutte:"))
      if regnetegn_inp != "=":
         if regnetegn_inp == "%":
            print("jeg kan ikke det enda")      #dette er egntlig bare for å hindre å misvise brukeren til å tro at det går ant å regne prosent
         else:
            regnetegn_liste.append(regnetegn_inp)
      else:
         print(comp(regnetall_liste,regnetegn_liste))
         fortsett=int(input("fortsett med svar(1) eller nytt regnestykke (2)"))     #dette er starten på å fortsette, den skal legge last_regnetegn inn og ta den derfra