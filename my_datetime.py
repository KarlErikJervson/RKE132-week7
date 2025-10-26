import datetime

now = datetime.datetime.now()

print(now.year) #kuvab praeguse aasta (2025)
print(now.month) #kuvab praeguse kuu numbri (10)
print(now.day) #kuvab kuupäeva (1-31)
print(now.hour) #kuvab tunni (0-23)

weekday = now.strftime("%A") #kuvab nädalapäeva %A täismahus %a lühendatud vorm
print(weekday)