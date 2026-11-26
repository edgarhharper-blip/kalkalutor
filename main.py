import time             #brukte gpt til å finne ut av hva denne libbenm het
print("velkommen til kulelator, her skriver du inn hvor mange ledd og så hvert ledd og regnetegn imellom")
time.sleep(1)
leddm=int(input("hvor mange ledd?:"))
rtstr=[]
rsstr=[]        #den skiller imellom tall og +og- og sånt
no=0    
for i in range(leddm):
    ledd = float(input("skriv inn ledd"))
    rtstr.append(ledd)
for i in range(leddm-1):
    raken = str(input("regnetengn:"))
    rsstr.append(raken) 

for i in rtstr:
    if no < len(rsstr):
        print(rtstr[no],rsstr[no])
    no=no+1