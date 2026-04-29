
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid", palette="Set2", font_scale=1.05)

# ── Load the Dataset ─────────────────────────────────────────
# seaborn ships with several classic datasets built-in.
# It downloads the CSV from GitHub on the first run and caches it.
df = sns.load_dataset("iris")
# Confirm it loaded correctly before doing anything else
print("✅ Dataset loaded successfully!")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")

# ── Shape ────────────────────────────────────────────────────
# .shape returns a tuple: (number_of_rows, number_of_columns)
print("=" * 55)
print("  DATASET SHAPE")
print("=" * 55)
print(f"  Rows    : {df.shape[0]}")
print(f"  Columns : {df.shape[1]}")

# ── Column Names ─────────────────────────────────────────────
# .columns gives an Index object; .tolist() converts it to a plain list
print("\n" + "=" * 55)
print("  COLUMN NAMES")
print("=" * 55)
print(f"  {df.columns.tolist()}")

# ── First 5 rows ─────────────────────────────────────────────
# .head() is almost always the very first thing you run on new data
print("\n" + "=" * 55)
print("  FIRST 5 ROWS  —  .head()")
print("=" * 55)
print(df.head())

# ── Last 5 rows ──────────────────────────────────────────────
# .tail() verifies the file didn't get cut off
print("\n" + "=" * 55)
print("  LAST 5 ROWS  —  .tail()")
print("=" * 55)
print(df.tail())

# ── Data types and null counts ───────────────────────────────
# .info() is arguably the single most important inspection command
print("\n" + "=" * 55)
print("  DTYPES & NULL COUNTS  —  .info()")
print("=" * 55)
df.info()
# ── Summary statistics — all numerical columns ───────────────
# .describe() computes 8 key statistics for every numeric column
print("  DESCRIPTIVE STATISTICS  —  .describe()")
print("=" * 55)
print(df.describe().round(2))

# ── How many flowers per species? ────────────────────────────
print("  SPECIES DISTRIBUTION  —  .value_counts()")
print("=" * 55)
print(df["species"].value_counts())

# ── Missing values audit ─────────────────────────────────────
# .isnull() returns True/False for every cell

print("  MISSING VALUES AUDIT  —  .isnull().sum()")
print("=" * 55)
missing_per_column = df.isnull().sum()
total_missing = missing_per_column.sum()

if total_missing == 0:
    print("  Zero missing values — this dataset is clean.")
else:
    print(f"  Total missing values: {total_missing}")
    print(missing_per_column[missing_per_column > 0])

# Create a canvas with 1 row and 2 columns of subplots
# fig  = the entire figure (like the whole page)
# axes = an array of the 2 individual plot panels
fig, axes = plt.subplots(
    nrows=1,
    ncols=2,
    figsize=(14, 5)   # Width=14 inches, Height=5 inches
)

# Overall title for the entire figure (sits above both subplots)
fig.suptitle(
    "Iris Dataset — Feature Relationships by Species",
    fontsize=16,
    fontweight="bold",
    y=1.02             # Nudge the title slightly above the plots
)

# ── Plot 1: Sepal measurements ───────────────────────────────
sns.scatterplot(
    data=df,
    x="sepal_length",
    y="sepal_width",
    hue="species",      # Color-code each dot by its species
    palette="Set2",     # Colorblind-friendly 3-color palette
    s=80,               # Dot size in points squared
    alpha=0.85,         # Transparency: 0=invisible, 1=fully opaque
    edgecolors="white", # White ring around each dot for clarity
    linewidth=0.5,
    ax=axes[0]          # Tell seaborn which subplot panel to draw on
)
axes[0].set_title("Sepal: Length vs. Width", fontsize=13, fontweight="bold")
axes[0].set_xlabel("Sepal Length (cm)", fontsize=11)
axes[0].set_ylabel("Sepal Width (cm)", fontsize=11)
axes[0].legend(title="Species", fontsize=9)
axes[0].grid(True, linestyle="--", alpha=0.4)

# ── Plot 2: Petal measurements ───────────────────────────────
# Petal measurements are typically FAR more discriminative for species
sns.scatterplot(
    data=df,
    x="petal_length",
    y="petal_width",
    hue="species",
    palette="Set2",
    s=80,
    alpha=0.85,
    edgecolors="white",
    linewidth=0.5,
    ax=axes[1]
)
axes[1].set_title("Petal: Length vs. Width", fontsize=13, fontweight="bold")
axes[1].set_xlabel("Petal Length (cm)", fontsize=11)
axes[1].set_ylabel("Petal Width (cm)", fontsize=11)
axes[1].legend(title="Species", fontsize=9)
axes[1].grid(True, linestyle="--", alpha=0.4)

# Automatically adjust spacing so titles and labels don't overlap
plt.tight_layout()

# Save the figure to disk (always save before plt.show() )
plt.savefig("scatter_plots.png", dpi=150, bbox_inches="tight")
plt.show()
print("Scatter plots saved → scatter_plots.png")
pair_grid = sns.pairplot(
    df,
    hue="species",
    palette="Set2",
    diag_kind="kde",    # Smooth density curve on the diagonal
    plot_kws={
        "alpha": 0.7,
        "s": 45,
        "edgecolor": "white",
        "linewidth": 0.3
    },
    height=2.4
)
pair_grid.fig.suptitle(
    "Pair Plot — All Feature Combinations",
    y=1.02,
    fontsize=14,
    fontweight="bold"
)
plt.savefig("pair_plot.png", dpi=150, bbox_inches="tight")
plt.show()
print("Pair plot saved → pair_plot.png")

numerical_features = df.select_dtypes(include="number").columns.tolist()

# 2-row × 2-column grid: one histogram per feature
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle(
    "Iris Dataset — Feature Distributions by Species",
    fontsize=16,
    fontweight="bold"
)

# .flatten() converts the 2D axes array [[ax1,ax2],[ax3,ax4]]
# into a 1D array [ax1, ax2, ax3, ax4] for easy iteration
axes_flat = axes.flatten()

# Define consistent colors for each species
# (matching our scatter plot's Set2 palette)
species_colors = {
    "setosa":     "#66c2a5",
    "versicolor": "#fc8d62",
    "virginica":  "#8da0cb"
}

for i, feature in enumerate(numerical_features):
    ax = axes_flat[i]

    # Draw one histogram per species on the same axes panel
    # Overlapping with alpha transparency lets you compare distributions
    for species_name, color in species_colors.items():

        # Boolean indexing: keep only rows where species == this species_name
        # Then select only the column we want
        filtered_values = df[df["species"] == species_name][feature]

        ax.hist(
            filtered_values,
            bins=15,             # Divide the value range into 15 buckets
            alpha=0.65,          # 65% opacity so overlapping bars are visible
            color=color,
            label=species_name,
            edgecolor="white",   # White border between bars
            linewidth=0.5
        )

    # Draw a vertical dashed line at the overall mean of this feature
    # This gives a reference point to see how the species compare
    feature_mean = df[feature].mean()
    ax.axvline(
        x=feature_mean,
        color="#2c3e50",
        linestyle="--",
        linewidth=1.6,
        label=f"Overall mean: {feature_mean:.2f} cm"
    )

    # Clean up the title: "petal_length" → "Petal Length"
    clean_title = feature.replace("_", " ").title()
    ax.set_title(clean_title, fontsize=12, fontweight="bold")
    ax.set_xlabel("Value (cm)", fontsize=10)
    ax.set_ylabel("Count", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(True, linestyle="--", alpha=0.35, axis="y")

plt.tight_layout()
plt.savefig("histograms.png", dpi=150, bbox_inches="tight")
plt.show()
print("Histograms saved → histograms.png")

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle(
    "Iris Dataset — Feature Distributions & Outlier Detection",
    fontsize=16,
    fontweight="bold"
)

axes_flat = axes.flatten()

for i, feature in enumerate(numerical_features):
    ax = axes_flat[i]

    # ── Layer 1: Box plots ───────────────────────────────────
    # x="species": creates one box per species side by side
    # y=feature:   the values being measured and summarized
    sns.boxplot(
        data=df,
        x="species",
        y=feature,
        palette="Set2",
        width=0.52,           # Narrower boxes look cleaner
        linewidth=1.4,
        flierprops={          # Style the outlier markers
            "marker": "D",           # Diamond shape (◆)
            "markerfacecolor": "#e74c3c",  # Red fill (universal "attention" color)
            "markeredgecolor": "#c0392b",
            "markersize": 5,
            "alpha": 0.85
        },
        ax=ax
    )

    # ── Layer 2: Strip plot (individual data points) ─────────
    # Overlaying a strip plot on the box plot is a professional technique.
    sns.stripplot(
        data=df,
        x="species",
        y=feature,
        color="#2c3e50",     # Dark charcoal dots
        size=3.8,
        alpha=0.45,          # Semi-transparent so they don't overpower the box
        jitter=True,         # Adds tiny horizontal noise so dots don't stack
        ax=ax
    )

    clean_title = feature.replace("_", " ").title()
    ax.set_title(clean_title, fontsize=12, fontweight="bold")
    ax.set_xlabel("Species", fontsize=10)
    ax.set_ylabel("Value (cm)", fontsize=10)
    ax.grid(True, linestyle="--", alpha=0.35, axis="y")

plt.tight_layout()
plt.savefig("box_plots.png", dpi=150, bbox_inches="tight")
plt.show()
print("Box plots saved → box_plots.png")



