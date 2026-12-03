# SCRATCH 1

x = "roygbv" * 500

yes = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"


oh = list(yes)
count = 0
r = 1
o = 2
y = 3
g = 4
b = 5
v = 6
pos = r
for i in oh:
  if i == 'r':
    total = r - pos
    if total <= 0:
      total +=6
      count +=total
    else:
      count += total
    pos = r
  if i == 'o':
    total = o - pos
    if total <= 0:
      total +=6
      count +=total
    else:
      count += total
    pos = o
  if i == 'y':
    total = y - pos
    if total <= 0:
      total +=6
      count +=total
    else:
      count += total
    pos = y
  if i == 'g':
    total = g - pos
    if total <= 0:
      total +=6
      count +=total
    else:
      count += total
    pos = g
  if i == 'b':
    total = b - pos
    if total <= 0:
      total +=6
      count +=total
    else:
      count += total
    pos = b
  if i == 'v':
    total = v - pos
    if total <= 0:
      total +=6
      count +=total
    else:
      count += total
    pos = v

print(count)

  