import yfinance as yf
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os
import warnings

warnings.filterwarnings('ignore')

# Configuration
COMPANIES = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "BRK-B", "LLY", "V", "JPM", "UNH", "AVGO", "JNJ", "WMT", "PG", "MA", "HD", "CVX", "MRK"]
PERIODS = {
    "2022": {"start": "2022-01-01", "end": "2023-01-01"},
    "2023": {"start": "2023-01-01", "end": "2024-01-01"}
}
VISUALIZATION_FILE = "results/network_visualization.png"
OUTPUT_FILE = "results/solution_output.txt"

def process_period(year, start_date, end_date):
    print(f"[{year}] Fetching historical data from yfinance...")
    try:
        data = yf.download(COMPANIES, start=start_date, end=end_date, progress=False)["Close"]
    except Exception as e:
        print(f"[{year}] Error fetching data: {e}")
        return None, None, None
        
    if data.empty:
        print(f"[{year}] Error: No data fetched.")
        return None, None, None
    
    data = data.ffill().bfill()
    
    print(f"[{year}] Calculating correlations...")
    returns = data.pct_change().dropna()
    correlation = returns.corr()
    
    G = nx.Graph()
    edge_data = []
    
    companies_list = list(correlation.columns)
    for i in range(len(companies_list)):
        for j in range(i + 1, len(companies_list)):
            c1 = companies_list[i]
            c2 = companies_list[j]
            corr_value = correlation.loc[c1, c2]
            weight = 1 - corr_value
            G.add_edge(c1, c2, weight=weight)
            edge_data.append({"source": c1, "target": c2, "weight": weight})
            
    csv_file = f"data/network_data_{year}.csv"
    pd.DataFrame(edge_data).to_csv(csv_file, index=False)
    print(f"[{year}] Network data saved to {csv_file}")
    
    print(f"[{year}] Computing Minimum Spanning Tree...")
    mst = nx.minimum_spanning_tree(G)
    
    print(f"[{year}] Calculating Betweenness Centrality...")
    centrality = nx.betweenness_centrality(mst, weight='weight')
    
    return G, mst, centrality

def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    results = {}
    
    with open(OUTPUT_FILE, "w") as f:
        f.write("Stock Market Network Optimization Analysis\n")
        f.write("========================================\n\n")
        
        for year, dates in PERIODS.items():
            G, mst, centrality = process_period(year, dates["start"], dates["end"])
            if not mst:
                continue
            
            results[year] = {
                "G": G,
                "mst": mst,
                "centrality": centrality
            }
            
            f.write(f"--- YEAR {year} ---\n")
            f.write("Minimum Spanning Tree Edges:\n")
            for edge in mst.edges(data=True):
                f.write(f"  {edge[0]} - {edge[1]} : Weight={edge[2]['weight']:.4f}\n")
            
            f.write("\nTop 5 Most Central Companies (Betweenness Centrality):\n")
            sorted_cent = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:5]
            for company, score in sorted_cent:
                f.write(f"  {company}: {score:.4f}\n")
            f.write("\n")
            
    print(f"Analysis results saved to {OUTPUT_FILE}")
    
    print("Creating Visualization...")
    if len(results) == 2:
        fig, axes = plt.subplots(1, 2, figsize=(18, 9))
        
        for idx, (year, data) in enumerate(results.items()):
            ax = axes[idx]
            mst = data["mst"]
            centrality = data["centrality"]
            
            ax.set_title(f"{year} Minimum Spanning Tree (Node size ~ Centrality)", fontsize=16)
            
            pos = nx.spring_layout(data["G"], seed=42)
            
            node_sizes = [1500 + (centrality[node] * 5000) for node in mst.nodes()]
            
            nx.draw_networkx_nodes(mst, pos, ax=ax, node_color='lightblue', 
                                   node_size=node_sizes, edgecolors='black')
            nx.draw_networkx_labels(mst, pos, ax=ax, font_size=8, font_weight='bold')
            
            edge_labels = {(u, v): f"{d['weight']:.2f}" for u, v, d in mst.edges(data=True)}
            nx.draw_networkx_edges(mst, pos, ax=ax, width=2.0, edge_color='green')
            nx.draw_networkx_edge_labels(mst, pos, edge_labels=edge_labels, ax=ax, font_size=7)
            
        plt.tight_layout()
        plt.savefig(VISUALIZATION_FILE, dpi=300)
        print(f"Visualization saved to {VISUALIZATION_FILE}")

if __name__ == "__main__":
    main()
