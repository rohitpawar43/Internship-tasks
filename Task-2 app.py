from flask import Flask, render_template, jsonify
import pandas as pd
import numpy as np
import json

app = Flask(__name__)

def generate_data():
    np.random.seed(42)
    dates = pd.date_range(start='2025-01-01', end='2025-12-31', freq='D')
    products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
    regions = ['North', 'South', 'East', 'West']

    df = pd.DataFrame({
        'Date': np.random.choice(dates, 500),
        'Product': np.random.choice(products, 500),
        'Region': np.random.choice(regions, 500),
        'Sales': np.random.randint(100, 1000, 500)
    })

    df['Month'] = df['Date'].dt.to_period('M')
    return df

@app.route('/')
def index():
    df = generate_data()

    total_sales = int(df['Sales'].sum())
    avg_sales = round(float(df['Sales'].mean()), 2)
    top_product = df.groupby('Product')['Sales'].sum().idxmax()
    top_region = df.groupby('Region')['Sales'].sum().idxmax()

    return render_template('index.html',
                           total_sales=total_sales,
                           avg_sales=avg_sales,
                           top_product=top_product,
                           top_region=top_region)

@app.route('/api/charts')
def charts_data():
    df = generate_data()

    # 1. Histogram
    hist_data = df['Sales'].tolist()

    # 2. Bar chart - top products
    top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
    bar_labels = top_products.index.tolist()
    bar_values = top_products.values.tolist()

    # 3. Monthly trend
    monthly = df.groupby('Month')['Sales'].sum()
    line_labels = [str(m) for m in monthly.index]
    line_values = monthly.values.tolist()

    # 4. Pie chart - region
    region_sales = df.groupby('Region')['Sales'].sum()
    pie_labels = region_sales.index.tolist()
    pie_values = region_sales.values.tolist()

    return jsonify({
        'histogram': hist_data,
        'bar': {'labels': bar_labels, 'values': bar_values},
        'line': {'labels': line_labels, 'values': line_values},
        'pie': {'labels': pie_labels, 'values': pie_values}
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
