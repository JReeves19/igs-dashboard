import pandas as pd

df = pd.read_csv("igs_data.csv")
median_economy = df["economy_score"].median()
lower_group = [row for _, row in df.iterrows() if row["economy_score"] <= median_economy]
higher_group = [row for _, row in df.iterrows() if row["economy_score"] > median_economy]
lower_avg_inclusion = pd.DataFrame(lower_group)["inclusion_score"].mean()
higher_avg_inclusion = pd.DataFrame(higher_group)["inclusion_score"].mean()

print("Median economy score:", median_economy)
print("Average inclusion score, lower economy-score group:", lower_avg_inclusion)
print("Average inclusion score, higher economy-score group:", higher_avg_inclusion)