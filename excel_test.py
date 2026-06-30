import openpyxl

workbook = openpyxl.Workbook()
sheet = workbook.active
sheet.title = "Weather Log"

sheet["A1"] = "City"
sheet["B1"] = "Temperature"
sheet["C1"] = "Timestamp"

sheet["A2"] = "Mareno di Piave"
sheet["B2"] = 18.5
sheet["C2"] = "2026-06-30 10:24:13"

workbook.save("weather_report.xlsx")
print("Excel file created!")