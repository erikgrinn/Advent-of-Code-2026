# import statistics

# with open('./day_1/part_1.txt', 'r', encoding='utf-8') as file:
#     content = file.read()
#     print(content)
# statistics.multimode(content)

#python -m pip install pandas (just pip install is usually fine)
import pandas as pd

df = pd.read_csv('./day_1/part_1.txt')
print(df.head())
