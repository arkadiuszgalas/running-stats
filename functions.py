import datetime
def create_filename(workout_year, workout_month, workout_day):
   current_dt = datetime.datetime.now()
   workout_filename = 'running_' + workout_day + workout_month + workout_year + '_' + current_dt.strftime('%Y%m')
   return workout_filename
