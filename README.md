# G2: Imitation-learning line-follower in simulation

**Intern:** Nasiridinova Zakhida (I32)  **Mentor:** Tauheed Khan

## Question
Can behaviour cloning match a rule-based controller (P and PID) on a simulated line-following task with sensor noise and a changed track?

## Simulation and data
A 2D simulation in Python (no external dataset). A robot with 5 line sensors follows the line y = 0.5 sin(0.8x). The changed track is y = 0.5 sin(1.2x). Demonstrations: 40 expert runs (seeds 100-139). Test seeds: 0-4. See `docs/data_card.md`.

## How to run
Google Colab: open a notebook from `notebooks/` and run all cells.

Local computer:
1. `conda env create -f environment.yml`
2. `conda activate g2-line-follower`
3. `jupyter notebook`

| Notebook | Content |
|---|---|
| `00_explore.ipynb` | Simulation and rule-based baseline |
| `02_main_experiment_1.ipynb` | Behaviour cloning of the P controller |
| `03_ablation.ipynb` | Sensor noise test |
| `03_stats.ipynb` | Statistical tests |
| `04_pid_experiment.ipynb` | PID controller and its cloned policy |
| `05_pid_noise_track.ipynb` | PID with noise and changed track |

Figures 1 and 2: `python scripts/make_figures.py`. Figure 3: notebook 05.

## Results (mean of 5 seeds)
Changed track:

| Model | Success, 200% noise | Success, 400% noise |
|---|---|---|
| P controller | 1.0 | 0.2 |
| PID controller | 1.0 | 0.2 |
| Cloned PID policy | 0.8 | 0.0 |
| Noise-trained cloned PID policy | 1.0 | 0.2 |

On the original track, all four models succeeded in every run at all noise levels (0-400%).

![PID noise and track test](figures/fig3_pid_noise_track.png)

## Limitations
- Simple 2D simulation, not a physics engine; not tested on a real robot.
- Only 5 test seeds.
- DAgger was not implemented.

## References
See `docs/literature.md`
