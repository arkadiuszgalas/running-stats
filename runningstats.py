import config
import subprocess
from pathlib import Path
from functions import create_filename
from functions import get_gasoline_price

def copy_to_clipboard(text: str):
   subprocess.run(["pbcopy"],
      input=text.encode("utf-8"),
      check=True
)

# Workout date
workout_dt = input("Podaj datę treningu [yyyy/mm/dd]: ")
workout_year_str = workout_dt[0:4]
workout_month_str = workout_dt[5:7]
workout_day_str = workout_dt[8:10]

# Temperature
workout_temp = input("Podaj temperaturę powietrza: ")

# Heart rate
heartrate_two_min = input("Podaj wysokość tętna dwie minuty po treningu: ")
heartrate_drop = input("Podaj spadek tętna w ciągu dwóch minut po treningu: ")

# Gasoline consumption and distance
car_travel = input("Czy na trening jechałeś samochodem ? [t/n] ")
if car_travel.upper() == 'T':
   gasoline_consumption = input("Podaj średnie zużycie benzyny na trasie dojazdu: ")
   distance_travelled = input('Podaj przejechany dystans samochodem: ')
else:
   gasoline_consumption = '0'
   distance_travelled = '0'

# Preparing note to clipboard
clipboard_note = 'Temperatura ' + workout_temp + ' st. C. Tętno odpoczynku ' + heartrate_two_min + '/' + heartrate_drop + '.'
copy_to_clipboard(clipboard_note)

#process = subprocess.Popen('pbcopy', env={'LANG': 'en_US.UTF-8'}, stdin=subprocess.PIPE)
#process.communicate(clipboard_note.encode('UTF-8'))
print(' ')
print('Notatka zapisana do schowka:')
print(clipboard_note)

if car_travel.upper() == 'T':
   # Getting information about gasoline price
   gasoline_file = Path(config.gasoline_stats['gasoline_cost'])
   gasoline_price = get_gasoline_price(workout_year_str, workout_month_str, workout_day_str, gasoline_file)
   gasoline_cost = (gasoline_price * float(gasoline_consumption) * float(distance_travelled)) / 100
   print('Cena benzyny: ' + str(gasoline_price) + ' zł')
   print('Koszt dojazdu: ' + "%.2f" % gasoline_cost + ' zł')
else:
   gasoline_price = 0.0
   gasoline_cost = 0.0

# Checking if year directory exists
year_dir = Path(config.config_dirs['output_dir']) / Path(workout_year_str)
if not year_dir.exists():
   year_dir.mkdir()

month_dir = year_dir / Path(workout_month_str)
if not month_dir.exists():
   month_dir.mkdir()

# Creating file with workout
workout_file_n = create_filename(workout_year_str, workout_month_str, workout_day_str)
workout_file = month_dir / Path(workout_file_n)

workout_file_ins = open(workout_file, 'w')
workout_file_ins.write('Data treningu: ' + workout_year_str + '-' + workout_month_str + '-' + workout_day_str + '\n')
workout_file_ins.write('Temperatura: ' + workout_temp + ' st. C' + '\n')
workout_file_ins.write('Tętno odpoczynku: ' + heartrate_two_min + '/' + heartrate_drop + '\n')
if car_travel.upper() == 'T':
   workout_file_ins.write('Przejechany dystans: ' + str(distance_travelled) + ' km' + '\n')
   workout_file_ins.write('Średnie zużycie benzyny: ' + str(gasoline_consumption) + ' L/100 km' + '\n')
   workout_file_ins.write('Cena benzyny: ' + str(gasoline_price) + ' zł' + '\n')
   workout_file_ins.write('Koszt dojazdu: ' + "%.2f" % gasoline_cost + ' zł' + '\n')
else:
   workout_file_ins.write('Przejechany dystans: 0.0 km' + '\n')
workout_file_ins.write('Notatka do schowka: ' + clipboard_note + '\n')
workout_file_ins.close()
