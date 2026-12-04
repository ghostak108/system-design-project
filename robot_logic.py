from math import pi


def path_is_clear(distance_mm, limit_mm=100):
    return distance_mm is not None and distance_mm > limit_mm


def calibrated_line_threshold(reflections):
    if not reflections:
        raise ValueError("At least one reflection reading is required.")
    return _clamp(sum(reflections) / len(reflections) * 0.5)


def adaptive_line_threshold(current_threshold, reflections):
    target = calibrated_line_threshold(reflections)
    return _clamp(0.7 * current_threshold + 0.3 * target)


def compute_turn_rate(line_state):
    left = line_state["left"]
    center = line_state["center"]
    right = line_state["right"]
    if center and not left and not right:
        return 0
    if center and right and not left:
        return -120
    if center and left and not right:
        return 120
    if right and not center:
        return -220
    if left and not center:
        return 220
    return 0


def classify_incline(actual_motor_speed, target_linear_speed, wheel_diameter):
    if wheel_diameter <= 0:
        raise ValueError("Wheel diameter must be greater than zero.")
    if target_linear_speed == 0:
        return "flat"
    expected_motor_speed = (
        abs(target_linear_speed) * 360 / (pi * wheel_diameter)
    )
    ratio = abs(actual_motor_speed) / expected_motor_speed
    if ratio < 0.65:
        return "uphill"
    if ratio > 1.3:
        return "downhill"
    return "flat"


def _clamp(threshold):
    return max(10, min(70, threshold))
