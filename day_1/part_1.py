# import statistics

# with open('./day_1/part_1.txt', 'r', encoding='utf-8') as file:
#     content = file.read()
#     print(content)
# statistics.multimode(content)

#python -m pip install pandas (just pip install is usually fine)
import pandas as pd

df = pd.read_csv('./day_1/part_1.txt', header=None)
# print(df.Series.mode().tolist())
df_sorted = df.sort_values(by=0).reset_index(drop=True) # this serves no value
# print(df.info())
print(df_sorted)
counts = df.groupby(0).size().reset_index(name="count")
print(counts)
counts = counts.sort_values(["count", 0])
print(counts.head().to_string(index=False))
print(counts[0:3].to_string(index=False))
print(279 * 926 *631)

# min_count = counts["count"].min()
# least_often = counts.loc[counts["count"] == min_count, 0].tolist()





# from collections import Counter
# from pathlib import Path

# path = Path(__file__).with_name("part_1.txt")
# values = [
#     int(line) for line in path.read_text(encoding="utf-8").splitlines()
#     if line.strip()
# ]

# counts = Counter(values)
# top_three = counts.(3)
# print(top_three)
# print(top_three[0][0] * top_three[1][0] * top_three[2][0])
