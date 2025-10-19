import csv

def read_files(file_paths):
    data =[]
    try:
        for file_path in file_paths:
            with open(file_path, 'r', encoding='utf-8') as f:
                dict = csv.DictReader(f)
                for row in dict:
                    data.append(row)
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не найден: {file_path}")
    except Exception as e:
        raise Exception(f"Ошибка чтения файла {file_path}: {e}")
    
    return data