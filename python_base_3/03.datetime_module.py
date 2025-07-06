import datetime
 
# -----------------------------------Lesson 1 : date-----------------------------------  
d = datetime.date(2016, 7, 6)
tday = datetime.date.today() # to get the current local day

print(tday)
print(tday.day)
print(tday.month)
print(tday.year)

print(tday.weekday()) # monday 0 sunday 6
print(tday.isoweekday()) # monday 1 sunday 7

tdelta = datetime.timedelta(days = 7) # it helps to get difference between two times 
print(tday + tdelta)

# if we add or substract a date in another date then we get time delta
# timedelta = date1 - date2

b_day = datetime.date(2023, 12, 19 )
till_bday = b_day - tday
print(f"Time remaining for ur bday : {till_bday}")
print(f"Days remaining for ur bday : {till_bday.days}")
print(f"Seconds remaining for ur bday : {till_bday.total_seconds()}")

# -----------------------------Lesson 2 : time & datetime-----------------------------

t = datetime.time(9, 30, 45, 205645)
print(t)
print(t.hour)
print(t.minute)
print(t.second)
print(t.microsecond)

dt = datetime.datetime(2022, 4, 5, 12, 5, 10, 500000)
print(dt)
print(dt.date())
print(dt.time())

# dt_today = datetime.datetime.today() # it gives current datetime
dt_now = datetime.datetime.now() # it also gives current datetime but here u can also pass timezone
# dt_utcnow = datetime.datetime.utcnow()

# print(dt_today)
print(dt_now.strftime('%B %d, %Y')) # strftime is used to change time format 
# print(dt_utcnow)

dt_str = 'July 10, 2023'
dt_1 = datetime.datetime.strptime(dt_str, '%B %d, %Y')
print(dt_1)

# strftime - converts datetime to string
# strptime - converts string to datetime





























































