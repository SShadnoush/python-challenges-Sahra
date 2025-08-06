import csv
from collections import defaultdict

csv_path ='optional.csv'


total_sales = 0
count_sales = 0
sales_per_day = defaultdict(int)

with open(csv_path, mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        amount = int(row['amount'])
        date = row['date']

        total_sales += amount
        count_sales += 1
        sales_per_day[date] += amount


average_sales = total_sales / count_sales


max_sales_date = max(sales_per_day, key=sales_per_day.get)
max_sales_amount = sales_per_day[max_sales_date]


print(f"Total sales: {total_sales}")
print(f"Average sales: {average_sales:.5f}")
print(f"Max sales amount : {max_sales_amount} in {max_sales_date}")
