import numpy as np


class AngleSmoother:
    
    def __init__(self, window_size=5):
        self.window_size = window_size
        self.angles = []

    def smooth(self, angle):

        self.angles.append(angle)

        if len(self.angles) > self.window_size:
            self.angles.pop(0)

        return sum(self.angles) / len(self.angles)

def calculate_angle(a, b, c):
    """
    Calculate angle between three points.
    The angle is measured at point b.
    """

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine_angle = np.dot(ba, bc) / (
        np.linalg.norm(ba) * np.linalg.norm(bc)
    )

    cosine_angle = np.clip(cosine_angle, -1.0, 1.0)

    angle = np.degrees(np.arccos(cosine_angle))

    return angle