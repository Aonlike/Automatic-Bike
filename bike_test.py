import math
import unittest
from Bike import Bike


class MyTestCase(unittest.TestCase):
    def test_that_bike_is_off(self):
        actual = self.bike.is_off("off")
        expected = "yes bike is off"
        self.assertEqual(actual,expected)


        actual = self.bike.is_off("on")
        expected = "you are wrong"
        self.assertFalse(actual, expected)


    def test_that_bike_is_on(self):
        actual = self.bike.is_on("on")
        expected = "yes bike is on"
        self.assertEqual(actual,expected)

        actual = self.bike.is_on("off")
        expected = "you are wrong"
        self.assertEqual(actual, expected)

    def test_that_the_bike_is_on_gear_one(self):
        actual = self.bike.is_on_gear_one(15)
        expected = math.pow(16,2) - math.pow(15,2) / (2 * 10)
        self.assertEqual(actual,expected)

    def test_that_the_bike_is_on_gear_two(self):
        actual = self.bike.is_on_gear_two(20)
        expected = math.pow(26,2) - math.pow(24,2) / (2 * 15)
        self.assertEqual(actual,expected)

    def test_that_the_bike_is_on_gear_three(self):
        actual = self.bike.is_on_gear_three(30)
        expected = math.pow(38,2) - math.pow(35,2) / (2 * 20)
        self.assertEqual(actual,expected)

    def test_that_the_bike_is_on_gear_four(self):
        actual = self.bike.is_on_gear_four(40)
        expected = math.pow(48,2) - math.pow(44,2) / (2 * 25)
        self.assertEqual(actual,expected)




















    def test_that_bike_does_not_start_without_fuel(self):
        self.bike.start()
        result = self.bike.is_started()
        self.assertTrue(result)