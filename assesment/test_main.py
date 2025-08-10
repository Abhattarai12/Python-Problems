import unittest
import pandas as pd
from assesment.main import calculate_total_time_weighted_return
from assesment.main import replace_filters

class TestCalculateTotalTimeWeightedReturn(unittest.TestCase):
    def test_basic_case_positive(self):
        data = pd.DataFrame({
            'total_valuation': [100, 120, 150],
            'cash_flow': [0, 10, 0]
        })
        expected =pd.Series([0, 0.1, 0.25], name='hp')
        result = calculate_total_time_weighted_return(data)
        pd.testing.assert_series_equal(result, expected)
        print(result)

    def test_basic_case_negative(self):
        data = pd.DataFrame({
            'total_valuation': [100, 80, 60],
            'cash_flow': [0, 10, 0]
        })
        expected = pd.Series([0, ((80-10)/100)-1 , -0.25], name='hp')
        result = calculate_total_time_weighted_return(data)
        pd.testing.assert_series_equal(result, expected)


    def test_with_zero_valuation(self):
        data = pd.DataFrame({
            'total_valuation': [100, 0, 150],
            'cash_flow': [0, 10, 0]
        })
        # In this case, the second row will have a pre_value of 100, leading to a return of -1.1
        # Since 100+10 = 110, or a better way - 100 - 10 = 90 = -1.1, then 10 was added and all taken out.
        expected = pd.Series([0.0, -1.1, 0.0], name='hp').fillna(0)
        result = calculate_total_time_weighted_return(data)
        print(result)
        pd.testing.assert_series_equal(result, expected)

    def test_with_nan_and_zero(self):
        data = pd.DataFrame({
            'total_valuation': [0, 0, 0],
            'cash_flow': [0, 0, 0]
        })
        expected = pd.Series([0, float('nan'), float('nan')], name='hp').fillna(0)
        result = calculate_total_time_weighted_return(data)
        pd.testing.assert_series_equal(result, expected)

    def test_single_row(self):
        data = pd.DataFrame({
            'total_valuation': [100],
            'cash_flow': [0]
        })
        expected = pd.Series([0.0], name='hp')
        result = calculate_total_time_weighted_return(data)
        pd.testing.assert_series_equal(result, expected)

    def test_missing_columns(self):
        data = pd.DataFrame({'total_valuation': [100, 120]})
        with self.assertRaises(ValueError):
            calculate_total_time_weighted_return(data)

    def test_replace_filters(self):
        self.assertEqual(replace_filters('a?b?aa??a?bb??bb?a?b?b?b?b?b?b?b?b?b?b?b?b?b?b'), 'aabbaabbaabbaabbaabbababababababababababababab')
        self.assertEqual(replace_filters('??b??a'), 'aababa')
        self.assertEqual(replace_filters('aa?a??bb??bb??bb??bb??bb?bb???b?b'), 'aabababbaabbaabbaabbaabbabbaabbab')


if __name__ == '__main__':
    unittest.main()