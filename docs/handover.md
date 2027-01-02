# G2 Handover Note: Imitation-Learning Line-Follower

Intern: Nasiridinova Zakhida (I32)
Mentor: Tauheed Khan

## What this project does
A small neural network (MLP) learns to steer a line-following robot
by copying a controller. The robot exists only in a 2D Python
simulation. We test how sensor noise and a changed track affect it.

## Where things are (branch g2/I32)
- notebooks/00_explore.ipynb: first simulation and P controller
- notebooks/02_main_experiment_1.ipynb: behaviour cloning
- notebooks/03_ablation.ipynb: sensor noise test
- notebooks/03_stats.ipynb: paired t-test
- notebooks/04_pid_experiment.ipynb: PID controller
- notebooks/05_pid_noise_track.ipynb: noise and changed track
- scripts/make_figures.py: makes the figures
- results/: CSV result tables
- figures/: final figures

## How to rerun
1. Open a notebook from this branch in Google Colab.
2. Choose Runtime -> Run all.
3. Download the result files and put CSV files into results/.
4. To remake the figures, run from the repository root:
   python scripts/make_figures.py

## Main results
- Training track: P controller, cloned policy and noise-trained
  policy finished all runs at 0-400% added noise.
- Noise training gave no clear advantage at 400% noise (p = 0.065).
- Changed track: the policy cloned from PID had a success rate of
  0.8 at 200% noise and 0.0 at 400%.

## Limitations
- Simple 2D simulation, not tested on a real robot.
- Only 5 test seeds and two line shapes.

## Next steps
- Try DAgger (planned, not done yet).
- Test more line shapes and more seeds.
