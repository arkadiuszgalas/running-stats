import config
from pathlib import Path
from functions import create_filename
from functions import get_gasoline_price

print(config.config_dirs['output_dir'])

# Workout date
workout_dt = input("Enter workout date [yyyy/mm/dd]:\n")
workout_year_str = workout_dt[0:4]
workout_month_str = workout_dt[5:7]
workout_day_str = workout_dt[8:10]

# Temperature
workout_temp = input("Enter temperature during workout:\n")

# Heart rate
heartrate_two_min = input("Enter heart rate value two minutes after the workout:\n")
heartrate_drop = input("Enter heart rate drop value two minutes after the workout:\n")

# Getting information about gasoline price
print(config.gasoline_stats['gasoline_cost'])
gasoline_file = Path(config.gasoline_stats['gasoline_cost'])
gasoline_price = get_gasoline_price(workout_year_str, workout_month_str, workout_day_str, gasoline_file)
print('Gasoline price: ' + str(gasoline_price))

# Checking if year directory exists
year_dir = Path(config.config_dirs['output_dir']) / Path(workout_year_str)
print(str(year_dir))
if not year_dir.exists():
   year_dir.mkdir()

month_dir = year_dir / Path(workout_month_str)
if not month_dir.exists():
   month_dir.mkdir()

print(str(month_dir))

# Creating file with workout
workout_file_n = create_filename(workout_year_str, workout_month_str, workout_day_str)
workout_file = month_dir / Path(workout_file_n)

workout_file_ins = open(workout_file, 'w')
workout_file_ins.write('Workout date: ' + workout_year_str + '-' + workout_month_str + '-' + workout_day_str + '\n')
workout_file_ins.write('Temperature: ' + workout_temp + '\n')
workout_file_ins.write('Heart rate drop: ' + heartrate_two_min + '/' + heartrate_drop)
workout_file_ins.close()
