import math

# Physical parameters
M = 1.0
m = 0.2
l = 0.5
g = 9.81


def calculate_accelerations(theta, omega, F):

    # Mass matrix
    a11 = M + m
    a12 = m * l * math.cos(theta)

    a21 = m * l * math.cos(theta)
    a22 = m * l**2

    # Right-hand side
    b1 = F + m * l * math.sin(theta) * omega**2
    b2 = m * g * l * math.sin(theta)

    # Gaussian elimination
    factor = a21 / a11

    a22 = a22 - factor * a12
    b2 = b2 - factor * b1

    # Backward substitution
    theta_ddot = b2 / a22
    x_ddot = (b1 - a12 * theta_ddot) / a11

    return x_ddot, theta_ddot


def state_derivative(state, F):

    x, v, theta, omega = state

    x_ddot, theta_ddot = calculate_accelerations(
        theta, omega, F
    )

    return [v, x_ddot, omega, theta_ddot]


def run_test(test_name, angle, F):

    state = [0, 0, math.radians(angle), 0]

    result = state_derivative(state, F)

    print("\n" + "=" * 45)
    print(test_name)
    print("=" * 45)

    print("Initial angle:", angle, "degrees")
    print("Applied force:", F, "N")

    print("State derivatives:", result)
    print(f"Cart acceleration: {result[1]:.6f} m/s^2")
    print(f"Angular acceleration: {result[3]:.6f} rad/s^2")

    return result


if __name__ == "__main__":

    # Test 1: Uncontrolled inverted pendulum
    result1 = run_test(
        "TEST 1: Uncontrolled Pendulum", 10, 0
    )

    if result1[1] < 0 and result1[3] > 0:
        print("Test 1: PASSED")
    else:
        print("Test 1: FAILED")

    # Test 2: Upright equilibrium
    result2 = run_test(
        "TEST 2: Upright Equilibrium", 0, 0
    )

    if abs(result2[1]) < 1e-10 and abs(result2[3]) < 1e-10:
        print("Test 2: PASSED")
    else:
        print("Test 2: FAILED")

    # Test 3: Pendulum with applied force
    result3 = run_test(
        "TEST 3: Applied Force", 10, 5
    )

    if result3[1] > 0 and result3[3] < 0:
        print("Test 3: PASSED")
    else:
        print("Test 3: FAILED")