import pytest
import sys
from src.main import parse_arguments

def test_args_parse(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['main.py', '--files', 'prod1.csv', 'prod2.csv', '--report', 'average-rating'])

    args = parse_arguments()

    assert args.files == ['prod1.csv', 'prod2.csv']
    assert args.report == 'average-rating'


def test_args_parse_no_files(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['main.py', '--report', 'average-rating'])

    with pytest.raises(SystemExit):
        parse_arguments()


def test_args_parse_no_report(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['main.py', '--files', 'prod1.csv'])

    with pytest.raises(SystemExit):
        parse_arguments()