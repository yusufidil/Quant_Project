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
    
    print(f"[{year}] Calculating Degree Centrality...")
    centrality = nx.degree_centrality(mst)
    
    return G, mst, centrality

def graph_metrics(G):
    edges = G.edges(data=True)
    num_edges = len(edges)
    total_weight = sum(d['weight'] for (_, _, d) in edges)
    avg_weight = total_weight / num_edges if num_edges > 0 else 0
    return num_edges, total_weight, avg_weight

def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    results = {}
    
    # Process data
    for year, dates in PERIODS.items():
        G, mst, centrality = process_period(year, dates["start"], dates["end"])
        if mst:
            results[year] = {
                "G": G,
                "mst": mst,
                "centrality": centrality
            }

    if len(results) != 2:
        print("Error: Could not retrieve data for both years.")
        return

    # 1. Metrics Comparison
    print("Generating metrics...")
    with open("results/metrics.txt", "w") as f:
        for year, data in results.items():
            G, mst = data["G"], data["mst"]
            f_edges, f_total, f_avg = graph_metrics(G)
            m_edges, m_total, m_avg = graph_metrics(mst)
            reduction = (f_edges - m_edges) / f_edges * 100 if f_edges > 0 else 0
            
            f.write(f"--- YEAR {year} ---\n")
            f.write("Full Graph:\n")
            f.write(f"Edges: {f_edges}\n")
            f.write(f"Total Weight: {f_total:.4f}\n")
            f.write(f"Average Weight: {f_avg:.4f}\n")
            f.write("MST:\n")
            f.write(f"Edges: {m_edges}\n")
            f.write(f"Total Weight: {m_total:.4f}\n")
            f.write(f"Average Weight: {m_avg:.4f}\n")
            f.write(f"Edge Reduction: {reduction:.2f}%\n\n")

    # 2. Centrality Output
    print("Generating centrality...")
    with open("results/centrality.txt", "w") as f:
        for year, data in results.items():
            f.write(f"--- YEAR {year} ---\n")
            centrality = data["centrality"]
            top_nodes = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:3]
            for node, score in top_nodes:
                f.write(f"{node}: {score:.4f}\n")
            f.write("\n")

    # 3. Year Comparison
    print("Generating year comparison...")
    top_2022 = [node for node, _ in sorted(results["2022"]["centrality"].items(), key=lambda x: x[1], reverse=True)[:3]]
    top_2023 = [node for node, _ in sorted(results["2023"]["centrality"].items(), key=lambda x: x[1], reverse=True)[:3]]
    
    new_nodes = set(top_2023) - set(top_2022)
    dropped_nodes = set(top_2022) - set(top_2023)
    
    with open("results/year_comparison.txt", "w") as f:
        f.write("2022 Top Nodes: " + ", ".join(top_2022) + "\n")
        f.write("2023 Top Nodes: " + ", ".join(top_2023) + "\n")
        f.write("\nChange Analysis:\n")
        if new_nodes:
            f.write(f"New central nodes in 2023: {', '.join(new_nodes)}\n")
        else:
            f.write("No new central nodes appeared in the top 3.\n")
            
        if dropped_nodes:
            f.write(f"Nodes that lost central position in 2023: {', '.join(dropped_nodes)}\n")

    # 4. Managerial Insights
    print("Generating managerial insights...")
    f_edges, f_total, _ = graph_metrics(results["2023"]["G"])
    m_edges, m_total, _ = graph_metrics(results["2023"]["mst"])
    reduction = (f_edges - m_edges) / f_edges * 100
    
    insights = f"""Managerial Insights:
1. The MST significantly reduces network complexity by eliminating redundant connections (a reduction of {reduction:.1f}% in edges). This isolates the fundamental structure of the market.
2. The total weight of the MST is substantially lower than the full graph ({m_total:.2f} vs {f_total:.2f}), indicating an extraction of the most highly correlated (lowest risk/distance) paths.
3. In 2022, {top_2022[0]} emerged as one of the most central nodes, indicating it acted as a major hub and strong structural influencer across the market during that period.
4. By 2023, the top nodes shifted to include {', '.join(top_2023)}, pointing toward a change in the central forces driving the market correlation structure.
5. Overall, this temporal shift demonstrates evolving market dynamics, showing that portfolio managers must adapt their diversification strategies as new central players emerge.
"""
    with open("results/managerial_insights.txt", "w") as f:
        f.write(insights)

    # 5. Visualizations
    print("Creating Full Network and MST Visualizations...")
    
    fig_full, axes_full = plt.subplots(1, 2, figsize=(18, 9))
    fig_mst, axes_mst = plt.subplots(1, 2, figsize=(18, 9))
    
    for idx, year in enumerate(["2022", "2023"]):
        # Full Network Plot
        ax_f = axes_full[idx]
        G = results[year]["G"]
        ax_f.set_title(f"{year} Full Network", fontsize=16)
        pos_f = nx.circular_layout(G)
        nx.draw_networkx_nodes(G, pos_f, ax=ax_f, node_color='lightgray', node_size=800, edgecolors='black')
        nx.draw_networkx_labels(G, pos_f, ax=ax_f, font_size=8, font_weight='bold')
        nx.draw_networkx_edges(G, pos_f, ax=ax_f, alpha=0.1, edge_color='gray')
        
        # MST Plot
        ax_m = axes_mst[idx]
        mst = results[year]["mst"]
        centrality = results[year]["centrality"]
        ax_m.set_title(f"{year} Minimum Spanning Tree", fontsize=16)
        pos_m = nx.spring_layout(G, seed=42) # Use same layout baseline
        node_sizes = [1500 + (centrality[node] * 5000) for node in mst.nodes()]
        nx.draw_networkx_nodes(mst, pos_m, ax=ax_m, node_color='lightblue', node_size=node_sizes, edgecolors='black')
        nx.draw_networkx_labels(mst, pos_m, ax=ax_m, font_size=8, font_weight='bold')
        nx.draw_networkx_edges(mst, pos_m, ax=ax_m, width=2.0, edge_color='green')
        edge_labels = {(u, v): f"{d['weight']:.2f}" for u, v, d in mst.edges(data=True)}
        nx.draw_networkx_edge_labels(mst, pos_m, edge_labels=edge_labels, ax=ax_m, font_size=7)

    fig_full.tight_layout()
    fig_full.savefig("results/full_network.png", dpi=300)
    
    fig_mst.tight_layout()
    fig_mst.savefig("results/mst_network.png", dpi=300)
    
    print("Outputs successfully generated.")

if __name__ == "__main__":
    main()
