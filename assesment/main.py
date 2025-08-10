import pandas as pd

pd.set_option('display.max_rows', None)

def calculate_total_time_weighted_return(data: pd.DataFrame) -> pd.Series:

    req_columns = ['total_valuation', 'cash_flow']
    if not all(col in data.columns for col in req_columns):
        raise ValueError(f"DataFrame must contain the following columns: {req_columns}")

    data = data.copy()
    data['pre_value'] = data['total_valuation'].shift(1)
    data['hp'] = ((data['total_valuation'] - data['cash_flow']) / data['pre_value']) -1
    data['hp'] = data['hp'].replace([float('inf'), -float('inf')], 0.0).fillna(0)

    return data['hp']

def replace_filters(input_str: str ) -> str:

    characters = list(input_str)
    length_of_input_string = len(characters)

    def valid(sub_string, i):
        if i >= 2 and sub_string[i] == sub_string[i-1] == sub_string[i-2]:
            return False
        return True

    def replace_question_marks(large_string, i):
        if i == length_of_input_string:
            return True
        if large_string[i] != '?':
            if not valid(large_string, i):
                return False
            return replace_question_marks(large_string, i + 1)
        for letter in ['a', 'b']:
            large_string[i] = letter
            if valid(large_string, i) and replace_question_marks(large_string, i + 1):
                return True
            large_string[i] = '?'
        return False

    replace_question_marks(characters, 0)
    return ''.join(characters)


'''
Sources used - https://www.geeksforgeeks.org/python/python-pandas-dataframe-shift/
https://pandas.pydata.org/docs/user_guide/10min.html
 and the source provided to calculate TWR in the email. 
 
 For the replacing '?' with a or b, I used a similar approach I had previously used to tackle 
 a leetcode problem. 
 https://leetcode.com/problems/find-and-replace-in-string/description/
 
 
 Didn't get a chance to fully seperate these two files into different modules for this assessment
 due to time constraints.
'''


#print(replace_filters('a?b?aa??a?bb??bb?a?b?b?b?b?b?b?b?b?b?b?b?b?b?b'))
#print(replace_filters('??b??a'))
#print(replace_filters('aa?a??bb??bb??bb??bb??bb?bb???b?b'))

# result = pd.read_csv('test_data/sample_valuations.csv')
# result['total_weighted_return'] = calculate_total_time_weighted_return(result)
# print(result)
