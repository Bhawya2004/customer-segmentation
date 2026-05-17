"""
Customer Segmentation Dashboard — Flask Backend
Run: python app.py
Open: http://localhost:5000
"""

from flask import Flask, render_template, jsonify
import pandas as pd
import json
import os

app = Flask(__name__)

# ── Load data once at startup ──────────────────────────────────
def load_data():
    """Load clustered customer data."""
    paths = ['dataset/customers_final.csv', 'customers_final.csv']
    for p in paths:
        if os.path.exists(p):
            return pd.read_csv(p)
    print("⚠️  customers_final.csv not found. Run notebooks 1, 2, 3 first!")
    return pd.DataFrame()

DF = load_data()

# Cluster display names
CLUSTER_NAMES = {
    '0': 'Average Customers',
    '1': 'High Income, High Spend',
    '2': 'Low Income, High Spend',
    '3': 'High Income, Low Spend',
    '4': 'Low Income, Low Spend'
}
CLUSTER_COLORS = ['#E74C3C', '#3498DB', '#2ECC71', '#F39C12', '#9B59B6']

# ── Routes ─────────────────────────────────────────────────────

@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('index.html')


@app.route('/api/overview')
def api_overview():
    """Overall stats for the top cards."""
    if DF.empty:
        return jsonify({'error': 'Data not loaded. Run the notebooks first.'})

    data = {
        'total_customers': int(len(DF)),
        'num_clusters': int(DF['cluster'].nunique()),
        'avg_income': round(float(DF['income'].mean()), 1),
        'avg_score': round(float(DF['score'].mean()), 1),
        'gender_counts': DF['gender'].value_counts().to_dict()
    }
    return jsonify(data)


@app.route('/api/clusters')
def api_clusters():
    """Cluster summary stats."""
    if DF.empty:
        return jsonify([])

    clusters = []
    for i in range(5):
        grp = DF[DF['cluster'] == i]
        clusters.append({
            'id': i,
            'name': CLUSTER_NAMES.get(str(i), f'Cluster {i}'),
            'color': CLUSTER_COLORS[i],
            'size': int(len(grp)),
            'avg_age': round(float(grp['age'].mean()), 1),
            'avg_income': round(float(grp['income'].mean()), 1),
            'avg_score': round(float(grp['score'].mean()), 1),
            'pct': round(len(grp) / len(DF) * 100, 1)
        })
    return jsonify(clusters)


@app.route('/api/scatter/kmeans')
def api_scatter_kmeans():
    """K-Means scatter data (Income vs Score)."""
    if DF.empty:
        return jsonify([])

    points = []
    for _, row in DF.iterrows():
        points.append({
            'x': float(row['income']),
            'y': float(row['score']),
            'cluster': int(row['cluster']),
            'age': int(row['age']),
            'gender': str(row['gender'])
        })
    return jsonify(points)


@app.route('/api/scatter/pca')
def api_scatter_pca():
    """PCA scatter data."""
    if DF.empty or 'pca_x' not in DF.columns:
        return jsonify([])

    points = []
    for _, row in DF.iterrows():
        points.append({
            'x': round(float(row['pca_x']), 4),
            'y': round(float(row['pca_y']), 4),
            'cluster': int(row['cluster']),
            'age': int(row['age']),
            'income': float(row['income'])
        })
    return jsonify(points)


@app.route('/api/scatter/tsne')
def api_scatter_tsne():
    """t-SNE scatter data."""
    if DF.empty or 'tsne_x' not in DF.columns:
        return jsonify([])

    points = []
    for _, row in DF.iterrows():
        points.append({
            'x': round(float(row['tsne_x']), 4),
            'y': round(float(row['tsne_y']), 4),
            'cluster': int(row['cluster']),
            'age': int(row['age']),
            'income': float(row['income'])
        })
    return jsonify(points)


@app.route('/api/age_distribution')
def api_age_distribution():
    """Age distribution per cluster for bar chart."""
    if DF.empty:
        return jsonify([])

    bins = [18, 25, 35, 45, 55, 70]
    labels = ['18-24', '25-34', '35-44', '45-54', '55+']
    DF['age_group'] = pd.cut(DF['age'], bins=bins, labels=labels, right=False)

    result = {}
    for label in labels:
        result[label] = {}
        grp = DF[DF['age_group'] == label]
        for i in range(5):
            result[label][str(i)] = int((grp['cluster'] == i).sum())

    return jsonify(result)


if __name__ == '__main__':
    print('\n' + '='*50)
    print('  Customer Segmentation Dashboard')
    print('='*50)
    if DF.empty:
        print('  ⚠️  Run notebooks 1→2→3 first to generate data!')
    else:
        print(f'  ✅ Loaded {len(DF)} customers, {DF["cluster"].nunique()} clusters')
    print('  🌐 Open: http://localhost:5000')
    print('='*50 + '\n')
    app.run(debug=True, port=5000)
