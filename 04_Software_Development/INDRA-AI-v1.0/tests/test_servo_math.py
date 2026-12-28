import unittest
from indra.servo_math import target_to_angles

class ServoMathTests(unittest.TestCase):
    def test_center_maps_to_center(self):
        self.assertEqual(target_to_angles((320,240),(640,480)), (90,90))

    def test_right_moves_pan(self):
        pan, tilt = target_to_angles((420,240),(640,480))
        self.assertGreater(pan, 90)
        self.assertEqual(tilt, 90)

    def test_clamps_limits(self):
        pan, tilt = target_to_angles((9999,-9999),(640,480))
        self.assertEqual(pan, 180)
        self.assertEqual(tilt, 0)

if __name__ == "__main__":
    unittest.main()
