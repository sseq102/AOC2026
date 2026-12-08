seed = "bckpswvt"

rec = 100000000001227
length = 16

def get_character(position):
    count = 1

    while len(seed) + count * (count + 1) //2 < position:
        count +=1
    while count > 0:
        previous_length = len(seed) + (count - 1) * count // 2

        if position > previous_length:
            position =  previous_length + 2 * count - position

        count -= 1
    return seed[position - 1]


password = ""

for i in range(rec, rec + length):
    password += get_character(i)

print(password)