from collections import defaultdict

class Reports:
    def __init__(self):
        self.reports = {'average-rating': self.avg_rating}
    
    def generate(self, report, data):
        if report not in self.reports:
            raise ValueError(f"Неизвестный тип отчета: {report}. Допустимые: {list(self.reports.keys())}")
        
        return self.reports[report](data)

    def avg_rating(self, data):
        ratings_list = defaultdict(list)
        for row in data:
            brand = row['brand']
            rating = float(row['rating'])
            ratings_list[brand].append(rating)
    
        avg_ratings = []
        for brand, ratings in ratings_list.items():
            avg = sum(ratings) / len(ratings)
            avg_ratings.append([brand, round(avg, 2)])

        avg_ratings.sort(key=lambda x: x[1], reverse=True)

        return avg_ratings