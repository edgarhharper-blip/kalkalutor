import time             #brukte gpt til å finne ut av hva denne libbenm het
print("velkommen til kulelator, her skriver du inn hvor mange ledd og så hvert ledd og regnetegn imellom")
time.sleep(1)
leddm=int(input("hvor mange ledd?:"))
rtstr=[]
rsstr=[]            #den skiller imellom tall og +og- og sånt
while leddm >0:
    ledd = float(input("skriv inn ledd"))
    rtstr.append(ledd)
    raken = str(input("regnetengn:"))
    rsstr.append(raken) 
    leddm=leddm-1
#lag en lgreie for å legge sammenregn/estykkene
print()