import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# session 1

df = pd.read_csv("heart.csv")
print("shape:",df.shape)
print(df.head())
cols = ["age","chol","trestbps","thalach"]
print(df[cols])
print(df.describe())
data = df[cols].dropna()


fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(10, 8))
ax1.hist(data["age"], bins=20)
ax1.set_title("age distribution")
ax2.hist(data["chol"], bins=20)
ax2.set_title("cholesterol distribution")
ax3.hist(data["trestbps"], bins=20)
ax3.set_title("blood pressure distribution")
ax4.hist(data["thalach"], bins=20)
ax4.set_title("maximum heart rate distribution")
plt.tight_layout()
fig.savefig("heart_histograms.png")

fig, (ax1, ax2, ax3, ax4) = plt.subplots(1, 4, figsize=(20, 5))
stats.probplot(df["age"], dist="norm", plot=ax1)
ax1.set_title('Age Q-Q plot')
stats.probplot(df["chol"], dist="norm", plot=ax2)
ax2.set_title('Cholesterol Q-Q plot')
stats.probplot(df["trestbps"], dist="norm", plot=ax3)
ax3.set_title('trestbps Q-Q plot')
stats.probplot(df["thalach"], dist="norm", plot=ax4)
ax4.set_title('thalach Q-Q plot')
plt.tight_layout()
plt.savefig('heart_disease_qqplots.png')

for i in ["age", "chol", "trestbps", "thalach"]:
    print(f"H0 - data of {i} is normally distributed:")
    W, p = stats.shapiro(df[i])
    if p < 0.05:
        print("reject H0 -> NOT normal -> Mann-Whitney")
    else:
        print("fail to reject -> normal OK -> t-test")
    print(f"p={p}\n")

# session 2

healthy = df[df['target'] == 0]['thalach']
disease = df[df['target'] == 1]['thalach']
print(healthy.describe())
print(disease.describe())

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5), sharey=True)
ax1.hist(healthy, bins=20, color='blue')
ax1.set_title('thalach distribution for group healthy')
ax1.set_xlabel('thalach')
ax1.set_ylabel('frequency')
ax2.hist(disease, bins=20, color='red')
ax2.set_title('thalach distribution for group disease')
ax2.set_xlabel('thalach')
ax2.set_ylabel('frequency')
plt.tight_layout()
plt.savefig('heart_disease_thalach_groups.png')

for name, group in [("healthy", healthy), ("disease", disease)]:
    W, p = stats.shapiro(group)
    print(f"H0 - thalach of group {name} is normally distributed: p={p}")

U, p = stats.mannwhitneyu(disease, healthy)
print(f"Mann-Whitney: U={U}, p={p}")
if p < 0.05:
    print("reject H0 -> the groups really differ")
else:
    print("fail to reject -> no clear difference")

# check with a t-test (Welch, does not assume equal variances)
t, p_t = stats.ttest_ind(disease, healthy, equal_var=False)
print(f"Welch t-test: t={t}, p={p_t}")

sem_h = healthy.std() / np.sqrt(len(healthy))
sem_d = disease.std() / np.sqrt(len(disease))
print(f"healthy: mean={healthy.mean()}, sem={sem_h}")
print(f"disease: mean={disease.mean()}, sem={sem_d}")

plt.figure(figsize=(5, 5))
plt.errorbar(["healthy", "disease"], [healthy.mean(), disease.mean()],
             yerr=[sem_h, sem_d], fmt='o', capsize=8)
plt.ylabel('thalach')
plt.title('mean thalach with uncertainty (sem)')
plt.tight_layout()
plt.savefig('heart_disease_thalach_means.png')

# age vs thalach
r, p_r = stats.pearsonr(df["age"], df["thalach"])
rho, p_rho = stats.spearmanr(df["age"], df["thalach"])
print(f"Pearson r={r}, p={p_r}")
print(f"Spearman rho={rho}, p={p_rho}")

plt.figure(figsize=(6, 5))
plt.scatter(df["age"], df["thalach"])
plt.xlabel('age')
plt.ylabel('thalach')
plt.title('age vs maximum heart rate')
plt.tight_layout()
plt.savefig('heart_disease_age_thalach.png')

props = df["target"].value_counts(normalize=True)
print(props)
entropy = -(props * np.log2(props)).sum()
print(f"entropy of target = {entropy} bits (max is 1)")