# G2: Imitation-learning line-follower in simulation

**Intern:** Nasiridinova Zakhida (I32)  **Mentor:** Tauheed Khan
**Status:** Week 1 of 4 - simulation and rule-based baseline done

## Research question
How well does a line-following policy learned from expert demonstrations
(behavior cloning) perform, and does adding expert corrections (DAgger)
make it more robust to sensor noise and unseen situations?

## Approach
1. **Simulation (week 1, done).** A 2D simulation written in Python.
   A differential-drive robot with 5 line sensors follows a sine-shaped
   line, y = 0.5 sin(0.8x).
2. **Rule-based expert / baseline (week 1, done).** The expert turns the
   robot towards the line using the weighted position of the sensor
   readings. It is the reference for all later comparisons and also
   generates the demonstrations.
3. **Behavior cloning (week 2, planned).** A small model learns
   the mapping sensor values -> turn rate from the expert demonstrations.
4. **DAgger and robustness (week 3, planned).** The learned policy drives,
   the expert relabels its states, and the data set grows. Both methods are
   tested with sensor noise and different line shapes, 5 seeds each.
5. **Report and poster (week 4, planned).**

## Evaluation
- Mean and maximum distance from the line (m)
- Percentage of time on the line
- Number of demonstrations needed
- Results reported as mean over 5 seeds

## Week 1 results
| Model | Metric | Value |
|---|---|---|
| Rule-based expert | Mean offset (m) | 0.0203 |
| Rule-based expert | Max offset (m) | 0.0941 |

Raw numbers: `results/baseline.csv`
(columns: task, model, metric, value, seed).

## Repository structure
- `notebooks/` - Colab notebooks (`01_baseline.ipynb`)
- `results/` - result tables (CSV)
- `docs/` - proposal and other documents
- `environment.yml` - packages needed to run the project

## How to run
**In Google Colab (easiest):**
1. Open `notebooks/01_baseline.ipynb` from this repository in Colab.
2. Choose Runtime -> Run all.
3. The notebook plots the robot path, saves the expert demonstrations to
   `demo_expert.npz` and writes `results/baseline.csv`.

**On your own computer:**
1. `conda env create -f environment.yml`
2. `conda activate g2-line-follower`
3. `jupyter notebook` and open `notebooks/01_baseline.ipynb`

## Limitations
- The simulation is a simple 2D model, not a physics engine, so results
  may not transfer to a real robot.
- Week 1 contains only the rule-based baseline. The learned policies are
  not trained yet.

## References
To be added.
