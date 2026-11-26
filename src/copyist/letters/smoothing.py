from numpy import arange, array, linspace
from scipy.interpolate import CubicSpline

from copyist.letters.core import CoreLetter


class SmoothLetter:
    def __init__(self, original_letter: CoreLetter, num_points: int = 500) -> None:
        original_points = array(original_letter.average_list)

        t = arange(len(original_points))
        spline = CubicSpline(t, original_points, axis=0)

        t_new = linspace(0, len(original_points) - 1, num_points)

        self.final_smooth_list = spline(t_new).tolist()
