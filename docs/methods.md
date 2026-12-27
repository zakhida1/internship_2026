# Methods

## Simulation
I made a 2D line-following simulation in Python. The line is y = 0.5 sin(0.8x). The robot has 5 sensors, placed from -0.2 m to 0.2 m across the robot and 0.1 m ahead of it. A sensor value is exp(-(d/0.1)^2), where d is the vertical distance from the sensor to the line. The speed is constant (0.5 m/s), only the steering changes. The time step is 0.05 s.

The sensors always have Gaussian noise (std 0.02, negative values are set to 0). The robot starts at x = 0 with a random y between -0.1 m and 0.1 m. A run stops when the robot reaches x = 15 m (success), moves more than 0.3 m from the line (failure), or after 800 steps.

## Expert controller
The expert is a P controller. It estimates the line position as the weighted average of the sensor positions and multiplies it by 6. Steering is limited to -3 to 3 rad/s.

## Behaviour cloning
I recorded 40 expert runs (seeds 100-139), 25085 samples in total. A neural network (scikit-learn MLPRegressor, two hidden layers of 32 neurons, max 500 iterations, random_state 0) predicts the steering from the 5 sensor values. I also trained networks with 2, 5, 10 and 20 runs to see how many runs are needed.

## Noise test
A second network was trained on the 40 runs with extra input noise (10% of the standard deviation of each input). The expert, the first network and the noise-trained network were tested with added noise of 0, 5, 10 and 20%. There was no clear difference, so I added 50, 100, 200 and 400%.

## Evaluation
Test seeds 0-4 were not used for training. All controllers got the same added noise for the same seed. I measured success rate, lap time and mean distance from the line. Mean distance was compared with a paired t-test (5 pairs).

## Tools
Python, NumPy, pandas, scikit-learn, SciPy, matplotlib, Google Colab.
