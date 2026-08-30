
import unittest
import os

from time_series_visualizer import (
    draw_line_plot,
    draw_bar_plot,
    draw_box_plot
)


class UnitTests(unittest.TestCase):

    def test_line_plot(self):
        fig = draw_line_plot()
        self.assertIsNotNone(fig)
        self.assertTrue(os.path.exists("line_plot.png"))

    def test_bar_plot(self):
        fig = draw_bar_plot()
        self.assertIsNotNone(fig)
        self.assertTrue(os.path.exists("bar_plot.png"))

    def test_box_plot(self):
        fig = draw_box_plot()
        self.assertIsNotNone(fig)
        self.assertTrue(os.path.exists("box_plot.png"))


if __name__ == "__main__":
    unittest.main()

