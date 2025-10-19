import argparse
from tabulate import tabulate
from .file_reader import read_files
from .report_generator import Reports

def parse_arguments():
    parser = argparse.ArgumentParser(description='Анализ рейтинга брендов')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV файлам')
    parser.add_argument('--report', required=True, help='Тип отчёта')
    args = parser.parse_args()

    return args

def main():
    args = parse_arguments()

    try:
        data = read_files(args.files)

        report_generator = Reports()
        report = report_generator.generate(args.report, data)

        print(tabulate(report, headers=['brand', 'rating'], tablefmt='grid', showindex=range(1, len(report) + 1)))
    except Exception as e:
        print(e)

    
if __name__ == "__main__":
    main()
