import os
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/ablation_noise.csv")
os.makedirs("figures", exist_ok=True)
names = {"expert_P": "P controller", "bc_clean": "Cloned policy",
         "bc_noise_trained": "Noise-trained policy"}

def plot(metric, ylabel, filename):
    plt.figure(figsize=(7, 4.5))
    for model, label in names.items():
        g = df[(df.model == model) & (df.metric == metric)].groupby("noise_level").value
        plt.errorbar(g.mean().index*100, g.mean(), yerr=g.std(), marker="o", capsize=3, label=label)
    plt.xlabel("Added sensor noise, % of input std")
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.savefig("figures/" + filename, dpi=300, bbox_inches="tight")
    plt.close()

plot("mean_offset_m", "Mean offset from the line, m", "fig1_offset_vs_noise.png")
plot("lap_time_s", "Lap time, s", "fig2_laptime_vs_noise.png")
print("figures saved")

