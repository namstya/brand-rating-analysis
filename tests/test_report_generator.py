import pytest
import re
from src.report_generator import Reports

def test_unknow_type_report():
    data = [
        {'brand': 'samsung', 'rating': '4.6'},
        {'brand': 'apple', 'rating': '4.9'}
    ]
    reports = ['average-rating']
    expected_message = f'Неизвестный тип отчета: report. Допустимые: {reports}'

    report_generator = Reports()

    with pytest.raises(ValueError, match=re.escape(expected_message)):
        report_generator.generate('report', data)

def test_avg_rating():
    data = [
        {'brand': 'samsung', 'rating': '4.6'},
        {'brand': 'apple', 'rating': '4.9'},
        {'brand': 'samsung', 'rating': '4.8'},
        {'brand': 'apple', 'rating': '4.1'},
        {'brand': 'apple', 'rating': '4.7'},
        {'brand': 'samsung','rating': '4.2'}
    ]

    result = Reports.avg_rating('average-rating', data)

    brands = [item[0] for item in result]
    assert 'apple' in brands
    assert 'samsung' in brands

    for brand, avg_rating in result:
        if brand == 'apple':
            assert avg_rating == 4.57
        elif brand == 'samsung':
            assert avg_rating == 4.53


def test_avg_rating_sort():
    data = [
        {'brand': 'samsung', 'rating': '4.6'},
        {'brand': 'apple', 'rating': '4.9'},
        {'brand': 'xiaomi', 'rating': '4.1'},
        {'brand': 'samsung', 'rating': '4.8'},
        {'brand': 'apple', 'rating': '4.8'},
        {'brand': 'xiaomi', 'rating': '4.2'},
        {'brand': 'apple', 'rating': '4.7'},
        {'brand': 'samsung','rating': '4.2'}
    ]

    result = Reports.avg_rating('average-rating', data)

    brands = [item[0] for item in result]
    apple_index = brands.index('apple')
    samsung_index = brands.index('samsung')
    xiaomi_index = brands.index('xiaomi')
    assert apple_index < samsung_index < xiaomi_index



