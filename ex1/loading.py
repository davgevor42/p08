import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def simulate_matrix_data():
    np.random.seed(3)
    raw_matrix = np.random.uniform(low=5, high=95, size=(10, 2))
    return raw_matrix

def analyze_data(raw_data):
    server_names = ["first", "second"]
    df = pd.DataFrame(raw_data, columns=server_names)
    
    # The Magic Line:
    smoothed_df = df.rolling(window=10, min_periods=1).mean()
    return smoothed_df

def visualize_loading(df):
    plt.figure(figsize=(10, 6))
    for server in df.columns:
        plt.plot(df[server], label=server, linewidth=2)
    plt.savefig("matrix_analysis.png")

if __name__ == "__main__":
    rd = simulate_matrix_data()
    sd = analyze_data(rd)
    visualize_loading(sd)
    
