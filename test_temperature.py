import unittest
from temperature import celsius_to_fahrenheit


class TestCelsiusToFahrenheit(unittest.TestCase):

    def test_freezing_point(self):
        """0°C should equal 32°F (freezing point of water)"""
        self.assertEqual(celsius_to_fahrenheit(0), 32)

    def test_boiling_point(self):
        """100°C should equal 212°F (boiling point of water)"""
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_body_temperature(self):
        """37°C should equal 98.6°F (human body temperature)"""
        self.assertAlmostEqual(celsius_to_fahrenheit(37), 98.6, places=1)

    def test_negative_temperature(self):
        """-40°C should equal -40°F (point where both scales meet)"""
        self.assertEqual(celsius_to_fahrenheit(-40), -40)

    def test_negative_temperature_minus_10(self):
        """-10°C should equal 14°F"""
        self.assertEqual(celsius_to_fahrenheit(-10), 14)

    def test_room_temperature(self):
        """20°C should equal 68°F (typical room temperature)"""
        self.assertEqual(celsius_to_fahrenheit(20), 68)

    def test_decimal_value(self):
        """0.5°C should equal 32.9°F"""
        self.assertAlmostEqual(celsius_to_fahrenheit(0.5), 32.9, places=1)

    def test_large_value(self):
        """1000°C should equal 1832°F"""
        self.assertEqual(celsius_to_fahrenheit(1000), 1832)

    def test_return_type_is_float_or_int(self):
        """Result should be a number"""
        result = celsius_to_fahrenheit(25)
        self.assertIsInstance(result, (int, float))


if __name__ == '__main__':
    unittest.main()
