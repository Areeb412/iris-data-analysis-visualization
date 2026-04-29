# 🌸 Mastering Data Exploration & Visualization with the Iris Dataset
### Complete Beginner-to-Pro Guide — `uv` Environment + VS Code

---

> **What's different in this guide?**
> This guide uses **`uv`** — the fastest modern Python package manager — to set up your environment, and runs everything in **VS Code** using either a plain `.py` script or a **`.ipynb` notebook opened inside VS Code** (not Jupyter Lab). Every step is explained as if you've never done this before.

---

## 📖 Table of Contents

1. [What is `uv` and Why Should You Use It?](#1-what-is-uv-and-why-should-you-use-it)
2. [Installing `uv`](#2-installing-uv)
3. [Setting Up Your Project with `uv`](#3-setting-up-your-project-with-uv)
4. [Setting Up VS Code for This Project](#4-setting-up-vs-code-for-this-project)
5. [Understanding the Iris Dataset](#5-understanding-the-iris-dataset)
6. [Step 1 — Loading the Dataset](#6-step-1--loading-the-dataset)
7. [Step 2 — Inspecting the Data](#7-step-2--inspecting-the-data)
8. [Step 3 — Descriptive Statistics](#8-step-3--descriptive-statistics)
9. [Step 4 — Scatter Plots](#9-step-4--scatter-plots)
10. [Step 5 — Histograms](#10-step-5--histograms)
11. [Step 6 — Box Plots](#11-step-6--box-plots)
12. [Step 7 — Complete Production Script](#12-step-7--complete-production-script)
13. [Running Your Code in VS Code](#13-running-your-code-in-vs-code)
14. [Key Concepts Recap](#14-key-concepts-recap)
15. [What to Learn Next](#15-what-to-learn-next)

---

## 1. What is `uv` and Why Should You Use It?

### The Old Way (pip + venv)

Before `uv`, Python developers used a combination of tools that required multiple commands and were painfully slow:

```bash
# The old, slow way
python -m venv myenv          # Create a virtual environment
source myenv/bin/activate     # Activate it (Linux/Mac)
myenv\Scripts\activate        # Activate it (Windows)
pip install pandas seaborn    # Install packages (slow!)
```

The problem: `pip` is slow (sometimes taking minutes), and managing virtual environments manually is confusing for beginners.

### The New Way (`uv`)

`uv` is a next-generation Python package manager written in Rust. It replaces `pip`, `venv`, and even `pip-tools` with a single, blazing-fast tool.

| What it does | Old tool | `uv` equivalent |
|---|---|---|
| Create virtual environments | `python -m venv` | `uv venv` |
| Install packages | `pip install` | `uv add` |
| Run scripts | `python script.py` | `uv run script.py` |
| Lock dependencies | `pip freeze` | `uv lock` (automatic) |

**How much faster?** Installing pandas + seaborn + matplotlib takes ~45 seconds with pip. With `uv`, it takes ~2 seconds. No exaggeration.

**Why does isolation matter?** Every project should have its own isolated environment. If Project A needs pandas 1.5 and Project B needs pandas 2.0, without isolation they'd conflict and break each other. `uv` handles this automatically.

---

## 2. Installing `uv`

### On Windows

Open **PowerShell** (search for it in the Start menu) and run:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

After it finishes, **close and reopen** PowerShell. Then verify it worked:

```powershell
uv --version
```

You should see something like: `uv 0.5.x (...)`. If you do, you're good to go.

### On macOS / Linux

Open your **Terminal** and run:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

After it finishes, either restart your terminal or run:

```bash
source $HOME/.local/bin/env
```

Verify:

```bash
uv --version
```

### What just happened?

The installation command downloaded a single binary file and placed it in a folder on your system's PATH (a list of folders your terminal searches when you type a command). That's it — no admin rights needed on most systems, no complex setup.

---

## 3. Setting Up Your Project with `uv`

Now you'll create a proper, professional project structure. Follow every command exactly.

### Step 3.1 — Create a Project Directory

Open your terminal and navigate to wherever you keep your coding projects. Then:

```bash
# Create a new folder for this project
mkdir iris-eda
cd iris-eda
```

`mkdir` = make directory (create a folder)
`cd` = change directory (move into that folder)

### Step 3.2 — Initialize the `uv` Project

```bash
uv init
```

**What this creates:**

```
iris-eda/
├── .python-version     ← Pins the exact Python version for this project
├── pyproject.toml      ← The modern Python project configuration file
├── README.md           ← Project description (you can edit this later)
└── hello.py            ← A sample script (we'll replace this)
```

**What is `pyproject.toml`?**

This is the modern standard configuration file for Python projects (it replaced the old `setup.py` and `requirements.txt`). When you add packages, `uv` automatically writes them here. Anyone who clones your project can run `uv sync` to install everything exactly as you had it.

### Step 3.3 — Install the Required Libraries

```bash
uv add pandas matplotlib seaborn
```

**What happens:**
1. `uv` resolves which exact versions of each library work together
2. Downloads them from PyPI (the Python Package Index — the internet repository of Python packages)
3. Installs them into an isolated virtual environment inside `.venv/` in your project folder
4. Writes the exact versions to `uv.lock` (so your project is 100% reproducible)

After this runs, your project looks like:

```
iris-eda/
├── .venv/              ← Your isolated Python environment (never edit this manually)
├── .python-version
├── pyproject.toml      ← Now lists pandas, matplotlib, seaborn as dependencies
├── uv.lock             ← Exact version lock file (commit this to git!)
├── README.md
└── hello.py
```

### Step 3.4 — Install the Jupyter Kernel (for VS Code Notebooks)

Since you want to run notebooks **in VS Code** (not Jupyter Lab), you need to install `ipykernel` — the component that connects your `uv` virtual environment to VS Code's notebook runner:

```bash
uv add --dev ipykernel
```

The `--dev` flag means "this is a development tool, not a runtime dependency." Your code doesn't need `ipykernel` to run — only VS Code does to execute notebooks.

### Step 3.5 — Verify Everything Installed Correctly

```bash
uv run python -c "import pandas; import seaborn; import matplotlib; print('All libraries ready!')"
```

`uv run` executes the command inside your project's virtual environment without you having to manually activate it. If you see `All libraries ready!` — you're set.

### Step 3.6 — Create Your Python File

Delete the sample `hello.py` and create your project file:

```bash
# On Windows (PowerShell):
del hello.py
New-Item iris_eda.py

# On macOS/Linux:
rm hello.py
touch iris_eda.py
```

> **Note on file naming:** We use `iris_eda.py` (underscores, not hyphens). Python module names must use underscores. Never name Python files with hyphens (`iris-eda.py`) — it causes import errors.

---

## 4. Setting Up VS Code for This Project

### Step 4.1 — Install VS Code

Download from [code.visualstudio.com](https://code.visualstudio.com/) and install it.

### Step 4.2 — Install Required VS Code Extensions

Open VS Code, press `Ctrl+Shift+X` (Windows/Linux) or `Cmd+Shift+X` (Mac) to open the Extensions panel. Search for and install:

| Extension | Publisher | Why You Need It |
|---|---|---|
| **Python** | Microsoft | Core Python support — syntax highlighting, linting, running scripts |
| **Jupyter** | Microsoft | Run `.ipynb` notebook cells inside VS Code |
| **Pylance** | Microsoft | Intelligent code completion and type checking |

### Step 4.3 — Open Your Project in VS Code

In your terminal, while inside the `iris-eda` folder:

```bash
code .
```

The `.` means "open the current directory." VS Code will launch with your entire project folder visible in the sidebar.

### Step 4.4 — Select the `uv` Virtual Environment as Your Python Interpreter

This is the most important step. Without it, VS Code uses the wrong Python and can't find your installed libraries.

1. Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac) to open the Command Palette
2. Type: `Python: Select Interpreter`
3. Press Enter
4. Look for the option that shows your project's `.venv` path — it will look like:

   ```
   Python 3.x.x ('.venv': venv)
   ~/your-path/iris-eda/.venv/bin/python
   ```

5. Click it

**How to verify you selected the right one:** Look at the bottom-left corner of VS Code — it should show the Python version with `('.venv')` next to it.

> **If you don't see it in the list:** Click "Enter interpreter path..." and manually type `.venv/bin/python` (Mac/Linux) or `.venv\Scripts\python.exe` (Windows).

### Step 4.5 — Choose Your Running Mode in VS Code

You have two options for running code in VS Code. Pick whichever you prefer:

**Option A: Plain `.py` Script (Simplest)**
- Edit `iris_eda.py`
- Press `Ctrl+F5` to run it
- Output (text + charts) appears in the terminal and pop-up windows
- Best for: beginners who want simplicity

**Option B: Jupyter Notebook inside VS Code (Best of Both Worlds)**
- Create a file named `iris_eda.ipynb`
- VS Code opens it as an interactive notebook with runnable cells
- Each code block runs separately, showing output right below it
- Charts render inline inside VS Code — no pop-up windows
- Best for: EDA work where you want to run and see results cell by cell

**This guide supports both.** The code is identical — just the file extension and execution method differ.

#### How to Create a `.ipynb` Notebook in VS Code

1. In VS Code, press `Ctrl+Shift+P` → type `New Jupyter Notebook` → press Enter
2. Save the file as `iris_eda.ipynb` inside your `iris-eda` project folder
3. In the top-right of the notebook, click **"Select Kernel"**
4. Choose **"Python Environments"**
5. Select the `.venv` environment from your `iris-eda` project

You're now running a Jupyter notebook powered by your `uv` environment, entirely inside VS Code.

---

## 5. Understanding the Iris Dataset

Before writing a single line of code, always understand your data conceptually. Great data scientists understand their data domain before touching code.

### What is the Iris Dataset?

The Iris dataset was introduced by British statistician Ronald Fisher in 1936. It contains measurements of **150 iris flowers** from **3 different species**. It is the "Hello, World" of data science — every data scientist has worked with it.

### The 3 Species

```
1. Iris Setosa       — Smallest, compact petals, clearly distinct
2. Iris Versicolor   — Medium-sized, somewhat overlaps with Virginica
3. Iris Virginica    — The largest of the three
```

### The 4 Measurements (Features)

Each flower has 4 measurements in **centimeters**:

```
sepal_length  — Length of the sepal (the green leaf-like outer part)
sepal_width   — Width of the sepal
petal_length  — Length of the petal (the colorful inner part)
petal_width   — Width of the petal
```

And one **target label**:
```
species  — Which of the 3 species this flower belongs to
```

### The Dataset at a Glance

```
Total rows:    150  (50 flowers per species)
Total columns: 5    (4 measurements + 1 label)
Missing data:  None (perfectly clean — rare in real life!)
```

---

## 6. Step 1 — Loading the Dataset

### The Code

Open `iris_eda.py` (or create a cell in `iris_eda.ipynb`) and type:

```python
# ============================================================
#  IRIS DATASET — EXPLORATORY DATA ANALYSIS
#  Environment: uv | Editor: VS Code
# ============================================================

# ── Library Imports ──────────────────────────────────────────
# pandas: our data loading and manipulation library
import pandas as pd

# matplotlib: the foundational Python charting library
import matplotlib.pyplot as plt

# seaborn: high-level, beautiful statistical visualizations
# built on top of matplotlib
import seaborn as sns

# ── Global Visual Style ──────────────────────────────────────
# Set a clean, professional look for ALL plots in this script.
# This one line affects every chart you draw below.
sns.set_theme(style="whitegrid", palette="Set2", font_scale=1.05)

# ── Load the Dataset ─────────────────────────────────────────
# seaborn ships with several classic datasets built-in.
# It downloads the CSV from GitHub on the first run and caches it.
df = sns.load_dataset("iris")

# Confirm it loaded correctly before doing anything else
print("✅ Dataset loaded successfully!")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")
```

### Running This Code

**If using `iris_eda.py`:** In VS Code terminal, run:
```bash
uv run python iris_eda.py
```

**If using `iris_eda.ipynb`:** Click the ▶ (play) button on the left side of the cell. The output appears directly below the cell.

### Expected Output

```
✅ Dataset loaded successfully!
   Shape: 150 rows × 5 columns
```

### Concept Deep-Dive: What is `sns.set_theme()`?

```python
sns.set_theme(style="whitegrid", palette="Set2", font_scale=1.05)
```

This sets global defaults for all charts drawn after this line:

- **`style="whitegrid"`** — White background with light grey horizontal grid lines. Clean and professional.
- **`palette="Set2"`** — A colorblind-friendly color set with 8 distinct colors.
- **`font_scale=1.05`** — Makes all text 5% larger than default. Easier to read.

Think of this like choosing your outfit once at the start of the day — everything you wear (every chart you draw) follows that style automatically.

### Concept Deep-Dive: What is a DataFrame?

A **DataFrame** (`df`) is pandas' core data structure — essentially a programmable spreadsheet:

```
   sepal_length  sepal_width  petal_length  petal_width species
0           5.1          3.5           1.4          0.2  setosa
1           4.9          3.0           1.4          0.2  setosa
```

- The numbers on the left (`0, 1, 2...`) are the **index** — row addresses starting from 0
- Each column is a `pd.Series` — a labeled array of values
- `df` is the universal convention. Every data scientist worldwide uses `df` for their main DataFrame

---

## 7. Step 2 — Inspecting the Data

### The Code

```python
# ============================================================
#  STEP 2: DATA INSPECTION
# ============================================================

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
```

### Expected Output

```
=======================================================
  DATASET SHAPE
=======================================================
  Rows    : 150
  Columns : 5

=======================================================
  COLUMN NAMES
=======================================================
  ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']

=======================================================
  FIRST 5 ROWS  —  .head()
=======================================================
   sepal_length  sepal_width  petal_length  petal_width species
0           5.1          3.5           1.4          0.2  setosa
1           4.9          3.0           1.4          0.2  setosa
2           4.7          3.2           1.3          0.2  setosa
3           4.6          3.1           1.5          0.2  setosa
4           5.0          3.6           1.4          0.2  setosa

=======================================================
  DTYPES & NULL COUNTS  —  .info()
=======================================================
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 150 entries, 0 to 149
Data columns (total 5 columns):
 #   Column        Non-Null Count  Dtype
---  ------        --------------  -----
 0   sepal_length  150 non-null    float64
 1   sepal_width   150 non-null    float64
 2   petal_length  150 non-null    float64
 3   petal_width   150 non-null    float64
 4   species       150 non-null    object
```

### Concept Deep-Dive: Reading `.info()` Output

The `.info()` output contains three critical pieces of information:

**1. Non-Null Count**
If a column shows `148 non-null` but your DataFrame has 150 rows, then 2 values are **missing** (stored as `NaN` — Not a Number). In this dataset every column shows `150 non-null`, meaning it's perfectly clean. Real-world datasets almost never are.

**2. Dtype (Data Type)**

| Dtype | Meaning | Example |
|---|---|---|
| `float64` | Decimal number (64-bit) | 5.1, 3.5 |
| `int64` | Integer (whole number) | 1, 42, 150 |
| `object` | Text / string | "setosa", "hello" |
| `bool` | True or False | True |
| `datetime64` | Date and time | 2024-01-15 |

If a column that should be numeric shows `object`, something went wrong during loading — perhaps the CSV had commas as decimal separators, or there was a text value hiding in the column.

**3. Memory Usage**
For large datasets (millions of rows), this tells you if the data fits in your computer's RAM before you try to process it.

---

## 8. Step 3 — Descriptive Statistics

### The Code

```python
# ============================================================
#  STEP 3: DESCRIPTIVE STATISTICS
# ============================================================

# ── Summary statistics — all numerical columns ───────────────
# .describe() computes 8 key statistics for every numeric column
# .round(2) limits output to 2 decimal places for readability
print("=" * 55)
print("  DESCRIPTIVE STATISTICS  —  .describe()")
print("=" * 55)
print(df.describe().round(2))

# ── How many flowers per species? ────────────────────────────
# .value_counts() counts how often each unique value appears
print("\n" + "=" * 55)
print("  SPECIES DISTRIBUTION  —  .value_counts()")
print("=" * 55)
print(df["species"].value_counts())

# ── Missing values audit ─────────────────────────────────────
# .isnull() returns True/False for every cell
# .sum() counts the True values (missing) per column
print("\n" + "=" * 55)
print("  MISSING VALUES AUDIT  —  .isnull().sum()")
print("=" * 55)
missing_per_column = df.isnull().sum()
total_missing = missing_per_column.sum()

if total_missing == 0:
    print("  ✅ Zero missing values — this dataset is clean.")
else:
    print(f"  ⚠️  Total missing values: {total_missing}")
    print(missing_per_column[missing_per_column > 0])
```

### Expected Output

```
=======================================================
  DESCRIPTIVE STATISTICS  —  .describe()
=======================================================
       sepal_length  sepal_width  petal_length  petal_width
count        150.00       150.00        150.00       150.00
mean           5.84         3.06          3.76         1.20
std            0.83         0.44          1.77         0.76
min            4.30         2.00          1.00         0.10
25%            5.10         2.80          1.60         0.30
50%            5.80         3.00          4.35         1.30
75%            6.40         3.30          5.10         1.80
max            7.90         4.40          6.90         2.50

=======================================================
  SPECIES DISTRIBUTION  —  .value_counts()
=======================================================
species
setosa        50
versicolor    50
virginica     50
Name: count, dtype: int64

=======================================================
  MISSING VALUES AUDIT  —  .isnull().sum()
=======================================================
  ✅ Zero missing values — this dataset is clean.
```

### Concept Deep-Dive: Every Row of `.describe()`

| Row | Statistical Term | Plain-English Meaning |
|---|---|---|
| `count` | Count of non-null values | How many valid (non-missing) values exist |
| `mean` | Arithmetic mean | Add all values, divide by count. The "average." |
| `std` | Standard deviation | How far values typically stray from the mean |
| `min` | Minimum | The smallest value in the column |
| `25%` | 1st Quartile (Q1) | 25% of values fall below this number |
| `50%` | Median / 2nd Quartile (Q2) | The exact middle value |
| `75%` | 3rd Quartile (Q3) | 75% of values fall below this number |
| `max` | Maximum | The largest value in the column |

### Concept Deep-Dive: Mean vs. Median

The `mean` is the average. The `median` is the middle value. Why does this matter?

Imagine 5 people's salaries: `$30k, $32k, $35k, $38k, $1,000k`

- **Mean** = ($30k + $32k + $35k + $38k + $1,000k) ÷ 5 = **$227k** (misleading!)
- **Median** = **$35k** (the actual middle — much more representative)

The millionaire (outlier) dragged the mean far from reality. In data science, when `mean` and `median` are very different, that's a sign of significant outliers in your data.

### Concept Deep-Dive: Standard Deviation and IQR

**Standard Deviation (std)** measures how spread out values are from the mean.

For `petal_length`: mean = 3.76, std = 1.77

The std is nearly 47% of the mean — enormous spread. This is your first clue that petal_length looks very different across species (setosa petals are ~1.5cm; virginica petals are ~5.5cm).

**IQR (Interquartile Range)** = Q3 − Q1. The range of the middle 50% of your data.

```
petal_length IQR = 5.10 - 1.60 = 3.50 cm
```

The IQR is used to define what counts as an outlier. The standard rule:
- **Lower fence** = Q1 − 1.5 × IQR
- **Upper fence** = Q3 + 1.5 × IQR
- Any value outside these fences = outlier

You'll see this visualized automatically in box plots.

---

## 9. Step 4 — Scatter Plots

### What is a Scatter Plot?

A scatter plot places each observation as a dot on a 2D grid. One feature on the X-axis, another on the Y-axis. Each dot = one flower. By coloring dots by species (`hue="species"`), you can instantly see whether species form separate clusters or overlap.

**Key question:** *"Do flowers of the same species tend to cluster together, or are they scattered randomly among other species?"*

### The Code

```python
# ============================================================
#  STEP 4: SCATTER PLOTS — Feature Relationships
# ============================================================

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

# Display the figure
# In a .py file: opens a pop-up window
# In a .ipynb in VS Code: renders inline below the cell
plt.show()

print("✅ Scatter plots saved → scatter_plots.png")
```

### Concept Deep-Dive: `plt.subplots()` Explained

```python
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(14, 5))
```

Think of this in layers:

- **`fig`** — The entire figure. Like a poster board.
- **`axes`** — An array of individual chart panels. Like taped-off sections of the poster board.
- **`nrows=1, ncols=2`** — One row of charts, two charts side by side.
- **`figsize=(14, 5)`** — The poster board is 14 inches wide and 5 inches tall.

When you have `(1, 2)`, axes is a 1D array: `[axes[0], axes[1]]`. When you have `(2, 2)`, axes becomes a 2D array and you need `axes[0][0]` or use `.flatten()` (shown in Steps 5 and 6).

### Concept Deep-Dive: `ax=axes[0]`

Every seaborn function accepts an `ax` parameter. This tells seaborn *which panel* to draw on. Without it, seaborn creates a new figure each time, which is not what you want when building multi-panel layouts.

### What You Should See

**Sepal scatter plot:** The three species overlap considerably, especially Versicolor and Virginica. Setosa stands slightly apart with shorter-but-wider sepals. Sepal measurements alone can't cleanly separate the species.

**Petal scatter plot:** A dramatically different picture. Setosa (bottom-left) is completely isolated from the other two species. Versicolor and Virginica are separated too, with only minor overlap. This clean separation is why petal measurements are the most valuable features for species classification.

**Professional Insight:** Features that visually separate categories in scatter plots are called *discriminative features*. In machine learning, these are the features that will contribute most to model accuracy.

### Bonus: The Pair Plot

```python
# ── Pair Plot: every feature vs every other feature ──────────
# This is the single fastest way to survey all relationships at once.
# It creates a grid: each feature on rows AND columns.
# - Off-diagonal: scatter plots of two different features
# - Diagonal: distribution of each single feature (kde = smooth curve)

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
print("✅ Pair plot saved → pair_plot.png")
```

---

## 10. Step 5 — Histograms

### What is a Histogram?

A histogram shows the **distribution** of a single feature — how values are spread across their range. The X-axis is the value range, cut into equal-width bins (buckets). The Y-axis is the count of data points that fall into each bin.

**Key questions:** *"What's the most common value? Is the distribution bell-shaped (normal) or skewed? Are there two peaks (bimodal) suggesting two groups in the data?"*

### The Code

```python
# ============================================================
#  STEP 5: HISTOGRAMS — Value Distributions
# ============================================================

# Get only the numeric columns (excludes 'species' which is text)
# select_dtypes is more robust than hardcoding column names —
# this pattern works on any dataset, not just iris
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
print("✅ Histograms saved → histograms.png")
```

### Concept Deep-Dive: Boolean Indexing

```python
filtered_values = df[df["species"] == species_name][feature]
```

This is one of pandas' most-used patterns. Let's slow it down:

```python
# Step 1: Create a True/False mask
mask = df["species"] == "setosa"
# Result: [True, True, True, ..., False, False, False, ...]
#          (True for rows 0-49, False for rows 50-149)

# Step 2: Apply the mask to the DataFrame — keeps only True rows
setosa_rows = df[mask]
# Result: A DataFrame with only the 50 setosa rows

# Step 3: Select just the column you want
setosa_petal_lengths = setosa_rows["petal_length"]
# Result: A Series of 50 petal length values for setosa flowers

# All three steps in one line (what we wrote above):
filtered_values = df[df["species"] == "setosa"]["petal_length"]
```

### Concept Deep-Dive: `bins` Parameter

The `bins` parameter controls how many "buckets" you divide the value range into. Choosing `bins`:

- **Too few bins (e.g., 3):** Too coarse — you lose detail and can't see the shape.
- **Too many bins (e.g., 100):** Too granular — the bars become tiny and the pattern disappears in noise.
- **Sweet spot (10–20):** For 50 data points per species, `bins=15` works well.

There's no universal rule. Experiment and pick what makes the shape clearest.

### What You Should See

**Petal Length:** The most dramatic chart. Setosa has a completely separate distribution (1–2 cm range), completely disconnected from Versicolor (3–5 cm) and Virginica (4.5–7 cm). The overall histogram (if you ignored species) would appear bimodal — a double-humped shape — which is a textbook signal that two distinct groups exist in the data.

**Sepal Width:** Setosa actually has *wider* sepals than the larger species — counterintuitive! This surprises almost every beginner. It shows why you must visualize data: assumptions are often wrong.

**Sepal Length:** The most overlapping distributions — difficult to separate species by sepal length alone.

---

## 11. Step 6 — Box Plots

### What is a Box Plot?

A box plot (box-and-whisker plot) compresses an entire distribution into a precise visual summary. It's the fastest way to compare multiple groups AND detect outliers simultaneously.

```
     ┌───────────────┐
─────┤               ├──────────  ← whiskers reach to 1.5×IQR
     │       ┼       │            ← median line
     └───────────────┘
 *                                ← outlier dot (beyond whisker)
Q1                Q3
```

| Part | What It Shows |
|---|---|
| Bottom of box | Q1 (25th percentile) |
| Line inside box | Median (50th percentile) |
| Top of box | Q3 (75th percentile) |
| Box height | IQR (middle 50% of data) |
| Whiskers | Extend to last point within 1.5×IQR of the box |
| Dots beyond whiskers | **Outliers** |

### The Code

```python
# ============================================================
#  STEP 6: BOX PLOTS — Outlier Detection & Group Comparison
# ============================================================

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
    # The box plot gives statistical summary; the strip plot shows
    # every raw data point — complete transparency.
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
print("✅ Box plots saved → box_plots.png")
```

### Concept Deep-Dive: Why Layer Two Plots?

Using both `boxplot` and `stripplot` together is a professional technique called a **"raincloud" style** (or hybrid plot). Here's why each layer matters:

**Box plot alone:** Shows the statistical summary but hides whether the data is smooth or lumpy, sparse or dense. You don't know if 50 points or 5 points went into that box.

**Strip plot alone:** Shows every point but makes it hard to read median, IQR, or spot outliers.

**Both together:** The box summarizes, the dots show reality. You get statistics AND transparency. Any professional EDA you see in research papers or industry reports will use this combination.

### Concept Deep-Dive: `jitter=True`

Without jitter, all 50 setosa dots with the same `petal_length` value would stack perfectly on top of each other — you'd see 1 dot when there are really 50. `jitter=True` adds tiny random horizontal offsets to each dot, spreading them out so you can see them all.

### What You Should See

**Sepal Width** will show the most outlier dots (the red diamonds) — particularly in setosa, which has a few flowers with unusually narrow sepals.

**Petal Length** shows the cleanest species separation. The three boxes don't even touch each other. If you drew a horizontal line at 2.5 cm, it would perfectly separate setosa from the other two species. This is essentially what a decision tree machine learning model does — it finds these exact cut-off points automatically.

**Petal Width** shows a similar story: the boxes are nearly completely separate, confirming petal measurements dominate in species classification.

---

## 12. Step 7 — Complete Production Script

Here is the complete, clean, production-ready script combining all steps. This is what you would commit to a real project repository.

```python
# ============================================================
#
#   IRIS DATASET EXPLORATORY DATA ANALYSIS
#   ─────────────────────────────────────
#   Environment : uv  (uv run python iris_eda.py)
#   Editor      : VS Code
#   Python      : 3.11+
#
#   Output files:
#       scatter_plots.png
#       pair_plot.png
#       histograms.png
#       box_plots.png
#
# ============================================================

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
```

---

## 13. Running Your Code in VS Code

### Option A: Running as a `.py` Script

Make sure your VS Code terminal is open (`Ctrl+`` ` in VS Code) and you're inside your `iris-eda` project folder.

```bash
# Always use uv run — it uses your project's virtual environment automatically
uv run python iris_eda.py
```

**What happens:**
- Text output prints in the terminal
- Chart windows pop up one at a time (close each one to see the next)
- PNG files are saved to your project folder

**Why `uv run` instead of just `python`?**
Plain `python` uses your system Python, which doesn't have your installed libraries. `uv run` automatically activates your project's `.venv` environment first, then runs the script. No manual activation needed.

### Option B: Running as a `.ipynb` Notebook in VS Code

1. Open `iris_eda.ipynb` in VS Code
2. In the top-right, confirm the kernel shows your `.venv` Python
3. Paste each code section into separate cells
4. Click the ▶ button (or press `Shift+Enter`) to run a cell
5. Charts render inline, immediately below the cell that created them

**Keyboard shortcut reference for VS Code notebooks:**

| Shortcut | Action |
|---|---|
| `Shift+Enter` | Run current cell, move to next |
| `Ctrl+Enter` | Run current cell, stay on it |
| `A` (command mode) | Insert cell above |
| `B` (command mode) | Insert cell below |
| `M` (command mode) | Change cell to Markdown |
| `Y` (command mode) | Change cell to Code |
| `Esc` | Enter command mode |
| `Enter` | Enter edit mode |

> **Command mode vs Edit mode:** Press `Esc` to stop typing and enter command mode (keyboard shortcuts work). Press `Enter` to start typing in a cell (edit mode). This is the same as Jupyter Lab but runs entirely inside VS Code.

### Final Project File Structure

After running everything, your `iris-eda` folder should look like:

```
iris-eda/
├── .venv/                  ← Virtual environment (managed by uv)
├── .python-version         ← Pinned Python version
├── pyproject.toml          ← Project configuration + dependencies
├── uv.lock                 ← Exact dependency lock file
├── iris_eda.py             ← Your main Python script
├── iris_eda.ipynb          ← Your notebook (if you created one)
├── scatter_plots.png       ← Generated by your code
├── pair_plot.png           ← Generated by your code
├── histograms.png          ← Generated by your code
├── box_plots.png           ← Generated by your code
└── README.md               ← Project description
```

---

## 14. Key Concepts Recap

### `uv` Commands Reference

| Command | What It Does |
|---|---|
| `uv init` | Initialize a new project with `pyproject.toml` |
| `uv add pandas` | Install a package and add it to `pyproject.toml` |
| `uv add --dev ipykernel` | Install a dev-only package (not needed in production) |
| `uv run python script.py` | Run a script inside the project's virtual environment |
| `uv sync` | Install all dependencies from `pyproject.toml` (for a fresh clone) |
| `uv remove pandas` | Uninstall a package |

### Pandas Methods Reference

| Method | What It Returns |
|---|---|
| `df.shape` | Tuple of (rows, columns) |
| `df.head(n)` | First n rows (default 5) |
| `df.tail(n)` | Last n rows (default 5) |
| `df.info()` | Column names, dtypes, non-null counts |
| `df.describe()` | count/mean/std/min/Q1/median/Q3/max for numeric columns |
| `df["col"].value_counts()` | Count of each unique value in a column |
| `df.isnull().sum()` | Count of missing values per column |
| `df.select_dtypes(include="number")` | Keep only numeric columns |
| `df[df["col"] == value]` | Filter rows by condition (boolean indexing) |
| `df["col"].mean()` | Average of a column |

### Visualization Reference

| Chart Type | Best For | Key Parameters |
|---|---|---|
| `sns.scatterplot` | Relationships between 2 numeric features | `hue`, `s`, `alpha` |
| `sns.pairplot` | All feature relationships at once | `diag_kind`, `hue` |
| `ax.hist` | Distribution of 1 feature | `bins`, `alpha` |
| `sns.boxplot` | Group comparison + outlier detection | `flierprops`, `width` |
| `sns.stripplot` | Individual data point overlay | `jitter`, `alpha` |

### Statistics Reference

| Term | Formula / Definition | Use Case |
|---|---|---|
| Mean | Sum ÷ Count | Central tendency; sensitive to outliers |
| Median | Middle value when sorted | Central tendency; robust to outliers |
| Std deviation | Avg distance from mean | Measures spread |
| Q1 / Q3 | 25th / 75th percentile | Defines the "middle half" of data |
| IQR | Q3 − Q1 | Range of middle 50%; used to define outliers |
| Outlier | Below Q1−1.5×IQR OR above Q3+1.5×IQR | Unusual values needing investigation |

---

## 15. What to Learn Next

### Week 1–2: Strengthen Your Foundation

1. **Try the Titanic dataset** — `sns.load_dataset("titanic")` — it has missing values, categorical features, and more complex patterns. Apply everything from this guide.

2. **Data Cleaning** — Learn `df.dropna()`, `df.fillna(value)`, `df.astype(dtype)`, and `df.rename(columns={})`.

3. **Correlation Heatmap** — Add this to your EDA toolkit:
   ```python
   sns.heatmap(df.select_dtypes(include="number").corr(),
               annot=True, fmt=".2f", cmap="coolwarm", center=0)
   ```

### Month 1–2: Intermediate Skills

4. **GroupBy operations** — `df.groupby("species").agg({"petal_length": ["mean", "std"]})` — compute statistics per group.

5. **Feature Engineering** — Create new columns from existing ones:
   ```python
   df["petal_area"] = df["petal_length"] * df["petal_width"]
   ```

6. **Your first ML model** — Use `scikit-learn` to classify iris species:
   ```bash
   uv add scikit-learn
   ```
   Then build a `KNeighborsClassifier` — the Iris dataset is the perfect first classification problem.

### Resources

| Resource | URL | Best For |
|---|---|---|
| pandas docs | pandas.pydata.org/docs | Official reference |
| seaborn gallery | seaborn.pydata.org/examples | Visual inspiration + code |
| `uv` docs | docs.astral.sh/uv | All `uv` commands explained |
| Kaggle Learn | kaggle.com/learn | Free hands-on courses (Pandas, Data Viz) |
| Real Python | realpython.com | Beginner-to-intermediate Python articles |

---

> **A note from your instructor:**
>
> You've done something that takes most beginners months to piece together on their own — you've set up a professional, reproducible Python environment with `uv`, configured VS Code correctly, and learned the core data exploration workflow used at companies like Google, Netflix, and every data-driven organization on the planet.
>
> The tools change. The fundamentals don't. Load the data. Inspect it. Describe it. Visualize it. That sequence is the same whether you're analyzing 150 flowers or 150 million transactions.
>
> Now go run the code. Break something. Fix it. That's how mastery is built. 🌸

---

*Guide: Iris Dataset EDA | Environment: `uv` | Editor: VS Code | Libraries: pandas · matplotlib · seaborn*
