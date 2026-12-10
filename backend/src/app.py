"""Optional Flask API serving processed dashboard data and filtered analysis."""
import json
from pathlib import Path
import pandas as pd
from flask import Flask, jsonify, request, send_from_directory
from data_analysis import analyze
ROOT=Path(__file__).resolve().parents[1]; PROJECT=ROOT.parent
# Serve the dashboard's css/, js/, and assets/ paths from the frontend directory.
app=Flask(__name__, static_folder=str(PROJECT/'frontend'), static_url_path='')
@app.get('/api/dashboard')
def dashboard():
    df=pd.read_csv(ROOT/'data/processed/cafe_sales_cleaned.csv', parse_dates=['transaction_date'])
    for col, arg in [('item','product'),('payment_method','payment_method'),('location','location')]:
        if request.args.get(arg): df=df[df[col].eq(request.args[arg])]
    if request.args.get('start'): df=df[df.transaction_date>=pd.to_datetime(request.args['start'])]
    if request.args.get('end'): df=df[df.transaction_date<=pd.to_datetime(request.args['end'])]
    return jsonify(analyze(df))
@app.get('/')
def index(): return send_from_directory(PROJECT/'frontend', 'index.html')
if __name__=='__main__': app.run(debug=True)
