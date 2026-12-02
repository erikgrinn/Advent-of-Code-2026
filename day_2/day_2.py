import pandas as pd

df = pd.read_csv('./day_2/input.txt', header=None)
df_list = list(df.values)
roygbv = 'roygb'*10**5
print (len(roygbv))
count = 0
for char in df_list[0][0]:
    print(char)
    count+=1
    if count == 3:
        break
    
    