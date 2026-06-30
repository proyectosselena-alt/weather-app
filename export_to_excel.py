import sqlite3
import openpyxl

conn = sqlite3.connect("weather_log.db")
cursor = conn.cursor()
cursor.execute("SELECT city, temperature, timestamp FROM logs")
rows = cursor.fetchall()
conn.close()

workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "Weather Log"

sheet["A1"] = "City"
sheet["B1"] = "Temperature"
sheet["C1"] = "Timestamp"

for i, row in enumerate(rows, start=2):
    sheet[f"A{i}"] = row[0]
    sheet[f"B{i}"] = row[1]
    sheet[f"C{i}"] = row[2]

workbook.save("weather_history.xlsx")
print("Exported", len(rows), "entries to Excel!")