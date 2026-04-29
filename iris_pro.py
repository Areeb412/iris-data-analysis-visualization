import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Global style ─────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="Set2", font_scale=1.05)
plt.rcParams["figure.dpi"] = 100

SPECIES_COLORS = {
    "setosa":     "#66c2a5",
    "versicolor": "#fc8d62",
    "virginica":  "#8da0cb"
}

# ============================================================
#  SECTION 1: LOAD & INSPECT
# ============================================================

df = sns.load_dataset("iris")
numerical_features = df.select_dtypes(include="number").columns.tolist()

print("=" * 55)
print("  IRIS DATASET — EXPLORATORY DATA ANALYSIS")
print("=" * 55)
print(f"\n  Shape   : {df.shape[0]} rows × {df.shape[1]} columns")
print(f"  Columns : {df.columns.tolist()}")
print(f"\n{df.head()}")

# ============================================================
#  SECTION 2: DESCRIPTIVE STATISTICS
# ============================================================

print(f"\n{df.describe().round(2)}")
print(f"\nSpecies distribution:\n{df['species'].value_counts()}")

missing = df.isnull().sum().sum()
status = "✅ None" if missing == 0 else f"⚠️  {missing} found"
print(f"\nMissing values: {status}")

# ============================================================
#  SECTION 3: SCATTER PLOTS
# ============================================================

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Feature Relationships by Species", fontsize=16,
             fontweight="bold", y=1.02)

scatter_pairs = [
    ("sepal_length", "sepal_width",  axes[0], "Sepal: Length vs. Width"),
    ("petal_length", "petal_width",  axes[1], "Petal: Length vs. Width"),
]

for x_col, y_col, ax, title in scatter_pairs:
    sns.scatterplot(
        data=df, x=x_col, y=y_col, hue="species",
        palette="Set2", s=80, alpha=0.85,
        edgecolors="white", linewidth=0.5, ax=ax
    )
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel(x_col.replace("_", " ").title() + " (cm)")
    ax.set_ylabel(y_col.replace("_", " ").title() + " (cm)")
    ax.legend(title="Species", fontsize=9)
    ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("scatter_plots.png", dpi=150, bbox_inches="tight")
plt.show()
print("✅ scatter_plots.png saved")

# ── Pair plot ─────────────────────────────────────────────────
pair_grid = sns.pairplot(
    df, hue="species", palette="Set2", diag_kind="kde",
    plot_kws={"alpha": 0.7, "s": 45, "edgecolor": "white", "linewidth": 0.3},
    height=2.4
)
pair_grid.fig.suptitle("Pair Plot — All Feature Combinations",
                        y=1.02, fontsize=14, fontweight="bold")
plt.savefig("pair_plot.png", dpi=150, bbox_inches="tight")
plt.show()
print("✅ pair_plot.png saved")

# ============================================================
#  SECTION 4: HISTOGRAMS
# ============================================================

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Feature Distributions by Species", fontsize=16, fontweight="bold")

for i, feature in enumerate(numerical_features):
    ax = axes.flatten()[i]
    for species_name, color in SPECIES_COLORS.items():
        ax.hist(
            df[df["species"] == species_name][feature],
            bins=15, alpha=0.65, color=color,
            label=species_name, edgecolor="white", linewidth=0.5
        )
    mean_val = df[feature].mean()
    ax.axvline(mean_val, color="#2c3e50", linestyle="--",
               linewidth=1.6, label=f"Mean: {mean_val:.2f}")
    ax.set_title(feature.replace("_", " ").title(),
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("Value (cm)")
    ax.set_ylabel("Count")
    ax.legend(fontsize=8)
    ax.grid(True, linestyle="--", alpha=0.35, axis="y")

plt.tight_layout()
plt.savefig("histograms.png", dpi=150, bbox_inches="tight")
plt.show()
print("✅ histograms.png saved")

# ============================================================
#  SECTION 5: BOX PLOTS
# ============================================================

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Feature Distributions & Outlier Detection",
             fontsize=16, fontweight="bold")

for i, feature in enumerate(numerical_features):
    ax = axes.flatten()[i]
    sns.boxplot(
        data=df, x="species", y=feature, palette="Set2",
        width=0.52, linewidth=1.4,
        flierprops={"marker": "D", "markerfacecolor": "#e74c3c",
                    "markeredgecolor": "#c0392b", "markersize": 5, "alpha": 0.85},
        ax=ax
    )
    sns.stripplot(
        data=df, x="species", y=feature,
        color="#2c3e50", size=3.8, alpha=0.45, jitter=True, ax=ax
    )
    ax.set_title(feature.replace("_", " ").title(),
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("Species")
    ax.set_ylabel("Value (cm)")
    ax.grid(True, linestyle="--", alpha=0.35, axis="y")

plt.tight_layout()
plt.savefig("box_plots.png", dpi=150, bbox_inches="tight")
plt.show()
print("✅ box_plots.png saved")

# ── Final summary ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("  ✅ EDA COMPLETE")
print("  Output files created:")
print("    • scatter_plots.png")
print("    • pair_plot.png")
print("    • histograms.png")
print("    • box_plots.png")
print("=" * 55)