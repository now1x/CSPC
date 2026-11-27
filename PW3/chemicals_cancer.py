import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("chemicals_cancer.csv")
print("shape:",df.shape)
print(df.head())
print(df.describe())

corr = df.corr()
print(corr)
print("benzene vs malignancy:", df["benzene"].corr(df["malignancy"]))
print("cadmium vs malignancy:", df["cadmium"].corr(df["malignancy"]))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5), sharey=True)
ax1.scatter(df["benzene"], df["malignancy"], s=8)
ax1.set_title("benzene vs malignancy")
ax1.set_xlabel("benzene")
ax1.set_ylabel("malignancy")
ax2.scatter(df["cadmium"], df["malignancy"], s=8)
ax2.set_title("cadmium vs malignancy")
ax2.set_xlabel("cadmium")
plt.tight_layout()
plt.savefig("chemicals_naive.png")

print("cadmium vs pollution_index:", df["cadmium"].corr(df["pollution_index"]))
print("benzene vs pollution_index:", df["benzene"].corr(df["pollution_index"]))

for low, high in [(40, 60), (45, 55), (48, 52)]:
    group = df[(df["pollution_index"] > low) & (df["pollution_index"] < high)]
    print(f"pollution between {low} and {high}, n={len(group)}")
    print("  benzene vs malignancy:", group["benzene"].corr(group["malignancy"]))
    print("  cadmium vs malignancy:", group["cadmium"].corr(group["malignancy"]))

band = df[(df["pollution_index"] > 45) & (df["pollution_index"] < 55)]

fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(10, 8), sharey=True)
ax1.scatter(df["benzene"], df["malignancy"], s=8)
ax1.set_title("benzene, all patients")
ax2.scatter(df["cadmium"], df["malignancy"], s=8)
ax2.set_title("cadmium, all patients")
ax3.scatter(band["benzene"], band["malignancy"], s=8, color='red')
ax3.set_title("benzene, pollution 45-55")
ax3.set_xlabel("benzene")
ax4.scatter(band["cadmium"], band["malignancy"], s=8, color='red')
ax4.set_title("cadmium, pollution 45-55")
ax4.set_xlabel("cadmium")
ax1.set_ylabel("malignancy")
ax3.set_ylabel("malignancy")
plt.tight_layout()
plt.savefig("chemicals_confounding.png")

def remove_pollution(col):
    slope, intercept = np.polyfit(df["pollution_index"], df[col], 1)
    return df[col] - (intercept + slope * df["pollution_index"])

mal = remove_pollution("malignancy")
print("partial corr benzene:", np.corrcoef(remove_pollution("benzene"), mal)[0, 1])
print("partial corr cadmium:", np.corrcoef(remove_pollution("cadmium"), mal)[0, 1])