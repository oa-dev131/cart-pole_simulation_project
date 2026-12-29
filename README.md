<<<<<<< HEAD
Numerical Simulation and Feedback Control of an Inverted Pendulum on a Cart
Final project for Introduction to Numerical Algorithms at BME.
=======
# Numerical Simulation and Feedback Control of an Inverted Pendulum on a Cart
>>>>>>> fd5474807df5185522015e8e665fae5239d88423

Team Members:

<<<<<<< HEAD
Omer Awan (FNQC14)
Adil Muhammad (BU9TKF)
Project Overview
This project aims to simulate and stabilize an inverted pendulum mounted on a moving cart.
=======
**Team Members:**

- Omer Awan (FNQC14)
- Adil Muhammad (BU9TKF)
>>>>>>> fd5474807df5185522015e8e665fae5239d88423

The coupled nonlinear equations of motion are derived using Newtonian mechanics and converted into four first-order differential equations using a state-space representation.

<<<<<<< HEAD
The equations are solved manually using numerical algorithms implemented in Python. A full-state feedback controller designed through pole placement is used to balance the pendulum near its upright equilibrium. VPython is used to visualize the system in 3D.

Numerical Methods Used
Gaussian Elimination: Calculates the linear and angular accelerations by solving the coupled equations of motion.
Euler Method: Provides a first-order numerical solution for comparison.
Runge–Kutta 4th Order (RK4): Provides a higher-accuracy numerical solution of the nonlinear equations.
Trapezoidal Rule: Calculates cumulative angular error and control effort.
Least-Squares Fitting: Determines the experimental convergence order of Euler and RK4.
Control Approach
Full-state feedback with pole placement is used to stabilize the inverted pendulum. The controller calculates the required horizontal force based on the cart position, cart velocity, pendulum angle and angular velocity.
=======
## Project Overview

This project aims to simulate and stabilize an inverted pendulum mounted on a moving cart.

The coupled nonlinear equations of motion are derived using Newtonian mechanics and converted into four first-order differential equations using a state-space representation.

The equations are solved manually using numerical algorithms implemented in Python. A full-state feedback controller designed through pole placement is used to balance the pendulum near its upright equilibrium. VPython is used to visualize the system in 3D.
>>>>>>> fd5474807df5185522015e8e665fae5239d88423

Eigenvalue analysis of the linearized system is used to design the controller and investigate local stability.

<<<<<<< HEAD
What We Will Test and Compare
Step-size effects: Comparison of numerical accuracy at different time steps.
Convergence: Comparison of theoretical and experimental convergence orders.
Energy conservation: Investigation of numerical energy drift in Euler and RK4.
Stability: Comparison of controlled and uncontrolled pendulum motion.
Disturbance recovery: Evaluation of the controller's performance after an external disturbance.
Computational efficiency: Comparison of computational cost and numerical accuracy.
Planned Project Structure
model.py — Nonlinear equations of motion and feedback control.
numerics.py — Numerical algorithms.
experiments.py — Numerical experiments and performance analysis.
animation.py — VPython 3D visualization.
test_model.py — Physical and numerical validation.
requirements.txt — Required Python packages.
README.md — Project documentation.
How to Run
Install dependencies: pip install -r requirements.txt Run numerical experiments: python experiments.py Run the simulation: python animation.py

Install dependencies: pip install -r requirements.txt
Run numerical experiments: python experiments.py
Run the simulation: python animation.py
=======
## Numerical Methods Used

1. **Gaussian Elimination:** Calculates the linear and angular accelerations by solving the coupled equations of motion.
2. **Euler Method:** Provides a first-order numerical solution for comparison.
3. **Runge–Kutta 4th Order (RK4):** Provides a higher-accuracy numerical solution of the nonlinear equations.
4. **Trapezoidal Rule:** Calculates cumulative angular error and control effort.
5. **Least-Squares Fitting:** Determines the experimental convergence order of Euler and RK4.

## Control Approach

Full-state feedback with pole placement is used to stabilize the inverted pendulum. The controller calculates the required horizontal force based on the cart position, cart velocity, pendulum angle and angular velocity.

Eigenvalue analysis of the linearized system is used to design the controller and investigate local stability.

---

## What We Will Test and Compare

- **Step-size effects:** Comparison of numerical accuracy at different time steps.
- **Convergence:** Comparison of theoretical and experimental convergence orders.
- **Energy conservation:** Investigation of numerical energy drift in Euler and RK4.
- **Stability:** Comparison of controlled and uncontrolled pendulum motion.
- **Disturbance recovery:** Evaluation of the controller's performance after an external disturbance.
- **Computational efficiency:** Comparison of computational cost and numerical accuracy.

---

## Planned Project Structure

- `model.py` — Nonlinear equations of motion and feedback control.
- `numerics.py` — Numerical algorithms.
- `experiments.py` — Numerical experiments and performance analysis.
- `animation.py` — VPython 3D visualization.
- `test_model.py` — Physical and numerical validation.
- `requirements.txt` — Required Python packages.
- `README.md` — Project documentation.

---

## How to Run
Install dependencies: pip install -r requirements.txt
Run numerical experiments: python experiments.py
Run the simulation: python animation.py
1. Install dependencies: `pip install -r requirements.txt`
2. Run numerical experiments: `python experiments.py`
3. Run the simulation: `python animation.py`
>>>>>>> fd5474807df5185522015e8e665fae5239d88423
