import datetime


my_time = "Jan 15, 2023 - 12:05:33"

# Преобразовать эту дату в питоновский формат
python_date = datetime.datetime.strptime(my_time, '%b %d, %Y - %H:%M:%S')
print(python_date)

# Распечатайте полное название месяца из этой даты
month_name = python_date.strftime('%B')
print(month_name)

# Распечатать дату в таком формате: "15.01.2023, 12:05"
new_format = python_date.strftime('%d.%m.%Y, %H:%M')
print(new_format)
