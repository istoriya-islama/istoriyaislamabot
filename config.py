from datetime import datetime
from hijridate import Gregorian
import os

token = os.getenv("BOT_TOKEN")
userID = ""
adminID = "-4200798803"

def searchWord(message, word):
    if word.lower() in message.text.lower():
        return True
    else:
        return False

def removeWord(message, word):
    text = message.text
    deleteWord = word

    new_message = text.replace(deleteWord, "", 1).strip()

    return new_message

def time():
    timeh = datetime.now().hour
    timem = datetime.now().minute
    times = datetime.now().second
    if timeh == 1 or timeh == 2 or timeh == 4 or timeh == 5 or timeh == 6 or timeh == 7 or timeh == 8 or timeh == 9  or timeh == 0:
        if timem == 1 or timem == 2 or timem == 4 or timem == 5 or timem == 6 or timem == 7 or timem == 8 or timem == 9  or timem == 0:
            if times == 1 or times == 2 or times == 4 or times == 5 or times == 6 or times == 7 or times == 8 or times == 9  or times == 0:
                time = "0" + str(timeh) + ":0" + str(timem) + ":0" + str(times)
                return "Сейчас время: " + time
            else:
                time = "0" + str(timeh) + ":0" + str(timem) + ":" + str(times)
                return "Сейчас время: " + time
        elif times == 1 or times == 2 or times == 4 or times == 5 or times == 6 or times == 7 or times == 8 or times == 9 or times == 0:
            time = str(timeh) + ":" + str(timem) + ":0" + str(times)
            return "Сейчас время: " + time
        else:
            time = "0" + str(timeh) + ":" + str(timem) + ":" + str(times)
            return "Сейчас время: " + time
    else:
        if timem == 1 or timem == 2 or timem == 4 or timem == 5 or timem == 6 or timem == 7 or timem == 8 or timem == 9 or timem == 0:
            if times == 1 or times == 2 or times == 4 or times == 5 or times == 6 or times == 7 or times == 8 or times == 9 or times == 0:
                time = str(timeh) + ":0" + str(timem) + ":0" + str(times)
                return "Сейчас время: " + time
            else:
                time = str(timeh) + ":0" + str(timem) + ":" + str(times)
                return "Сейчас время: " + time
        elif times == 1 or times == 2 or times == 3 or times == 4 or times == 5 or times == 6 or times == 7 or times == 8 or times == 9 or times == 0:
            time = str(timeh) + ":" + str(timem) + ":0" + str(times)
            return "Сейчас время: " + time
        else:
            time = str(timeh) + ":" + str(timem) + ":" + str(times)
            return "Сейчас время: " + time

def date():
    day = datetime.now().day
    month = datetime.now().month
    year = datetime.now().year
    if day == 1 or day == 2 or day == 3 or day == 4 or day == 5 or day == 6 or day == 7 or day == 8 or day == 9:
        if month == 1 or month == 2 or month == 3 or month == 4 or month == 5 or month == 6 or month == 7 or month == 8 or month == 9:
            date = "Сегодняшние дата по григорианскому: 0" + str(day) + ".0" + str(month) + "." + str(year)
            return date
        else:
            date = "Сегодняшние дата по григорианскому: 0" + str(day) + "." + str(month) + "." + str(year)
            return date
    else:
        if month == 1 or month == 2 or month == 3 or month == 4 or month == 5 or month == 6 or month == 7 or month == 8 or month == 9:
            date = "Сегодняшние дата по григорианскому: " + str(day) + ".0" + str(month) + "." + str(year)
            return date
        else:
            date = "Сегодняшние дата по григорианскому: " + str(day) + "." + str(month) + "." + str(year)
            return date

def dateHijri():
    today = datetime.today()
    hijriDate = Gregorian(today.year, today.month, today.day).to_hijri()

    day = hijriDate.day
    month = hijriDate.month
    year = hijriDate.year

    if day == 1 or day == 2 or day == 3 or day == 4 or day == 5 or day == 6 or day == 7 or day == 8 or day == 9:
        if month == 1 or month == 2 or month == 3 or month == 4 or month == 5 or month == 6 or month == 7 or month == 8 or month == 9:
            date = "Сегодняшние дата по хиджре: 0" + str(day) + ".0" + str(month) + "." + str(year)
            return date
        else:
            date = "Сегодняшние дата по хиджре: 0" + str(day) + "." + str(month) + "." + str(year)
            return date
    else:
        if month == 1 or month == 2 or month == 3 or month == 4 or month == 5 or month == 6 or month == 7 or month == 8 or month == 9:
            date = "Сегодняшние дата по хиджре: " + str(day) + ".0" + str(month) + "." + str(year)
            return date
        else:
            date = "Сегодняшние дата по хиджре: " + str(day) + "." + str(month) + "." + str(year)
            return date