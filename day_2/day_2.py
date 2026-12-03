import pandas as pd

df = pd.read_csv('./day_2/input.txt', header=None)


# part 1 (can also just use df[0] and do almost exact same on Series object)
# df_list = list(df.values)
# roygbv = 'roygbv'*10**5
# distance = 0
# i = 0
# for char in df_list[0][0]:
#     if char == roygbv[i]:
#         i+=6
#         distance += 6
#         continue
#     while roygbv[i] != char:
#         distance += 1
#         i+=1
#     print (char, distance)

# print(distance)


# part 2 
# input is missing y!
# solution should still work for any input

df_column = df[0]
just_roygbv = "roygbv"
distance = 0
new_string = ""
temp_char = "r" # instructions say we start at r
i=0
my_set = set()
while i < len(just_roygbv):
    # for char in 'rvvvrvvvrvvvvvvrrrr':
    for char in df_column[0]:
        if just_roygbv[-i] == char:
            difference = just_roygbv.index(temp_char) - just_roygbv.index(char) 
            # r to v (beginning to end loop fix)
            if difference == -5:
                distance -= 1 
            else:
                distance -= difference
            # my_set.add(difference)
            temp_char = char
            new_string+=char
            distance+=6
    i+=1
# distance -= (1 + 1 + 1 + 2) # no y

print(new_string, len(new_string), distance, my_set)

# note due to how strings are immutable in python:
# for cleaner and much better complexity use list:
new_chars = []

# inside the loop:
new_chars.append(char)

# after the loop:
new_string = "".join(new_chars)
    