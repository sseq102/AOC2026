# SCRATCH 2
x = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

y = x.split()
o = []
for i in y:
  i = int(i)
  o.append(i)
o.sort()
print(o)
count = 1
num1 = 0
num2 = 0
num3 = 0

counter1 = 10000
counter2 = 10000
counter3 = 10000
for i in range(len(o)):
  if i < len(o) - 1 and o[i] == o[i+1]:
    count +=1
  else:
      if count < counter1:
          counter3 = counter2
          num3 = num2
          counter2 = counter1
          num2 = num1
          counter1 = count
          num1 = o[i]
      elif count < counter2:
          counter3 = counter2
          num3 = num2
          counter2 = count
          num2 = o[i]
      elif count < counter3:
          counter3 = count
          num3 = o[i]
      count = 1

print(num1)
print(num2)
print(num3)
print(num1*num2*num3)