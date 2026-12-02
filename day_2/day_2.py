import pandas as pd

# part 1
df = pd.read_csv('./day_2/input.txt', header=None)
df_list = list(df.values)
roygbv = 'roygbv'*10**5
distance = 0
i = 0
count = 0
for char in df_list[0][0]:
    if char == roygbv[i]:
        i+=6
        distance += 6
        continue
    while roygbv[i] != char:
        distance += 1
        i+=1
    count += 1
    print (char, distance)

print(distance)


# part 2    