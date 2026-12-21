# Week 3 plan: robustness to sensor noise (G2)

Date: 21-Dec-2026
Intern: Nasiridinova Zakhida (I32)

## What I have done so far
I made a simple 2D line-follower simulation. Then I trained a
behaviour cloning policy (scikit-learn MLPRegressor) to copy the
P controller. I used 40 demonstration runs (seeds 100-139) and
tested the policy on seeds 0-4. Results:
- success rate: 1.0 on all 5 seeds
- lap time: about 31.3-31.45 s
- mean offset from the line: about 0.022-0.026 m

## Why I want to test noise
Real sensors are not perfect, and their readings can change a little
even when the robot does not move. I want to check if my policy can
still follow the line when its inputs are noisy.

## My question
How does sensor noise affect the P controller and my cloned policy?

## My hypothesis
I think that with more noise the robot will move further from the
line, and with strong noise it may fail to finish the lap. I also
think that a policy trained with noisy inputs will work better with
noise than the policy trained with clean inputs.

## What I will do
1. Add random (Gaussian) noise to the controller inputs.
2. Test the P controller and my current policy with this noise.
3. Train a new policy with noise added to the training inputs.
4. Compare all three in one table and one plot.

## Settings
- Noise levels: 0%, 5%, 10%, 20% of the standard deviation of each
  input in the demonstration data
- Test seeds: 0-4 (same as before)
- Metrics: success rate, lap time, mean offset
- Results file: results/ablation_noise.csv

## Possible problems
The noise levels may be too small or too big to show a clear
difference. If so, I will change them and write down why.
