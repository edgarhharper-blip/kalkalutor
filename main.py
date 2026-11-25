import time             #brukte gpt til å finne ut av hva denne libbenm het
print("velkommen til kulelator, her skriver du inn hvor mange ledd og så hvert ledd og regnetegn imellom")
time.sleep(1)
leddm=int(input("hvor mange ledd?:"))
rtstr=[]
rsstr=[]        #den skiller imellom tall og +og- og sånt
no=0    
while leddm >0:
    ledd = float(input("skriv inn ledd"))
    rtstr.append(ledd)
    if len(rtstr)<=leddm:
        raken = str(input("regnetengn:"))
        rsstr.append(raken) 
    leddm=leddm-1

for i in rtstr:
    if no < len(rsstr):
        print(rtstr[no],rsstr[no])
        no=no+1

    

