import time
print("dette er kalkulatoren men enda bedre!!!!")
time.sleep(1)
print("skriv inn regnestykket ditt og stopp med ","=","!")
time.sleep(1)
print("regnetegn som du kan bruke: + , - , *")
last_regnetegn=""
regnetegn_liste=[]
regnetall_liste=[]

while last_regnetegn != "=":
   time.sleep(0.5)
   regnetall_inp=int(input("tall:"))
   regnetall_liste.append(regnetall_inp)
   regnetegn_inp=str(input("regnetegn eller = for å avslutte:"))
   if regnetegn_inp != "=":
      regnetegn_liste.append(regnetegn_inp)
   last_regnetegn=regnetegn_inp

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
   svar = eval(liste) #bare så dere vet d så kan man gjøre denne oppgaven med to linjer kode med eval
   return svar
print(comp(regnetall_liste,regnetegn_liste))