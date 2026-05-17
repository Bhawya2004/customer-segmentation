# Customer Segmentation Project
## INT396 — Unsupervised Learning

---

## 📁 Project Structure

```
customer_segmentation/
│
├── dataset/
│   ├── Mall_Customers.xls      ← your dataset
│   ├── customers_clean.csv     ← clean data
│   ├── customers_clustered.csv ← K-Means output
│   └── customers_final.csv     ← PCA + t-SNE output
│
├── notebooks/
│   ├── 1_EDA.ipynb             ← Notebook 1: Explore the data
│   ├── 2_KMeans.ipynb          ← Notebook 2: Cluster customers
│   └── 3_PCA_vs_TSNE.ipynb     ← Notebook 3: Dimensionality reduction
│
├── templates/
│   └── index.html              ← Dashboard UI
│
├── app.py                      ← Flask web server
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### Step 1 — Install Libraries
```bash
pip install -r requirements.txt
```

### Step 2 — Run Notebooks IN ORDER
Open Jupyter:
```bash
jupyter notebook
```
Run: **1_EDA.ipynb** → **2_KMeans.ipynb** → **3_PCA_vs_TSNE.ipynb**

Each notebook saves a CSV/JSON file that the next one uses.

### Step 3 — Launch Dashboard
```bash
python app.py
```
Open browser: **http://localhost:5000**

---

## 📓 What Each Notebook Does

| Notebook | What You Learn |
|---|---|
| 1_EDA | Data shape, distributions, missing values, scatter plots |
| 2_KMeans | Elbow method, optimal k, cluster training, profiles |
| 3_PCA_vs_TSNE | Scree plot, biplot, t-SNE perplexity, comparison |

---

## 📊 Dashboard Features
- **Overview cards** — total customers, avg income, gender split
- **5 Cluster cards** — size, avg age/income/score per segment
- **Donut chart** — cluster proportions
- **Bar chart** — income vs spending by cluster
- **Scatter toggle** — switch between K-Means / PCA / t-SNE views
- **Stacked bar** — age group distribution per cluster

---

## 🎯 The 5 Customer Segments

| Cluster | Profile | Business Action |
|---|---|---|
| 0 | Average Customers | Standard campaigns |
| 1 | High Income, High Spend | VIP treatment |
| 2 | Low Income, High Spend | Loyalty rewards |
| 3 | High Income, Low Spend | Premium re-engagement |
| 4 | Low Income, Low Spend | Budget promotions |
