import pytest
import tempfile
import os
from src.file_reader import read_files

def test_read_files_one():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write('name,brand,price,rating\n')
        f.write('iphone 15,apple,999,4.9\n')
        f.write('galaxy s23 ultra,samsung,1199,4.8')
        temp_file = f.name

    try:
        data = read_files([temp_file])
        assert len(data) == 2
        assert data[0]['brand'] == 'apple'
        assert data[1]['name'] == 'galaxy s23 ultra'
    finally:
        os.remove(temp_file)

def test_read_files_several():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f1:
        f1.write('name,brand,price,rating\n')
        f1.write('iphone 15,apple,999,4.9\n')
        f1.write('redmi note 12,xiaomi,199,4.6')
        temp_file1 = f1.name

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f2:
        f2.write('name,brand,price,rating\n')
        f2.write('galaxy s23 ultra,samsung,1199,4.8')
        temp_file2 = f2.name

    try:
        data = read_files([temp_file1, temp_file2])
        assert len(data) == 3
        assert data[2]['brand'] == 'samsung'
        assert data[1]['name'] == 'redmi note 12'
    finally:
        os.remove(temp_file1)
        os.remove(temp_file2)

def test_read_files_invalid_file():
    with pytest.raises(FileNotFoundError):
        read_files(['invalid.csv'])