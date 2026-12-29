import datetime

def create_filename(workout_year, workout_month, workout_day):
   current_dt = datetime.datetime.now()
   workout_filename = 'running_' + workout_day + workout_month + workout_year + '_' + current_dt.strftime('%Y%m%d') \
      + '_' + current_dt.strftime('%H%M%S') + '.txt'
   return workout_filename

def get_gasoline_price(yearw, monthw, dayw, gasoline_file_input):
   year_int = int(yearw)
   month_int = int(monthw)
   day_int = int(dayw)

   d = datetime.date(year_int, month_int, day_int)
   data_petrol_file = open(gasoline_file_input, "r", encoding = "utf8")
   data_petrol = data_petrol_file.read()
   data_petrol_list = data_petrol.split("\n")
   data_petrol_file.close()

   petrol_price_found = 0
   for i in range(len(data_petrol_list)):
      year_beg = data_petrol_list[i][0:4]
      month_beg = data_petrol_list[i][5:7]
      day_beg = data_petrol_list[i][8:10]
      date_begin = datetime.date(int(year_beg), int(month_beg), int(day_beg))

      year_end = data_petrol_list[i][11:15]
      month_end = data_petrol_list[i][16:18]
      day_end = data_petrol_list[i][19:21]
      date_end = datetime.date(int(year_end), int(month_end), int(day_end))

      if d >= date_begin and d <= date_end:
         petrol_price_found = float(data_petrol_list[i][22:26])
   return petrol_price_found
