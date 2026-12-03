# SCRATCH 1

x = "roygbv" * 500

yes = "yybboovybrybvvroyorobrbvyyvyobvbyooyryoybbbyyborybobrbyoyovbbrvybovybvroyyobbvrobbrovryvvbovybrvobbyyybovbyyyoyrobrroryrboboyrvyrbroyyvooroyooobyboovrbbbbbovobbyroobrovyrvyrybobyybyybvovooovyvrorbvbvbyoyvbovrooyvvyovyyvrbvvyboyrbrvbrovbovrbvvoooryyvvoooybyyvrryroybbbbovvrrbvboobvobvvvvooobvbyrovovboooyorrbvrvoooybyyvoovobbyvooybybbovrobbvrbboyybvbobvvyvvbrbybobybbrvvbbvbvyoobovvyboboyobboovoooboyoobbvobbbybbooyyovyyvovbvoyvrooyorobrbobboyobrybrooovyyrrboovbbbvryyorboyyyboyybbvbbvvrbrobyoooyovooyybooooybvobbbobvoyyrrobybvbybboybybybyyobovyorbobbvvvvbvrvvoyovovobvvoobyryrrvyybyvoyooyyoboyyvyoobvrrrvrybbrbbvbbyyvoyooyvobvbrvbobryrvobvvvooyvoryybbbbyroryoooybbvbrvrbvooroyoboobyvobvvvyybyvoroobyoyboooybrorbrbrrvbvoybrvovooyyoobbvbvvbvoovvbyborvovborbbbbbrbvbybovyyryvobrbyvyvbvryvrboybororobybybbbooybvbbvboyrbbbryboyvvybvbvyvvovybyyoyrrbrbvryovvbybovvobbvoyoobyoyvoyoybbybvbybyyobyorvvobybovvyvbroyororbybvvbyrbboyrovoyobbbb"
rainbow_order = {
    'v': 1,
    'b': 2,
    'g': 3,
    'y': 4,
    'o': 5,
    'r': 6
}

oh = list(yes)
no = []
for i in oh[:]:
  if i == "r":
    no.append(i)
    oh.remove(i)
oh.sort(key=lambda x: rainbow_order[x])
for i in oh:
  no.append(i)
print(no)
count = 0
r = 1
o = 2
y = 3
g = 4
b = 5
v = 6
pos = r
for i in no:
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

  