import csv

DataPath = "DANE2024.csv"

def GetStationId(path=DataPath):
    try:
        ids = set()
        with open(path, newline='') as csvfile:
            csvreader = csv.reader(csvfile, delimiter=';')

            for row in csvreader:
                id = row[0].split(";")[0]
                ids.add(id)
    except FileNotFoundError:
        raise Exception("File not found")
    return list(ids)


def GetStationData(stationId,path=DataPath):
    data = []
    MonthlySum = []
    suma = 0
    last_month = "01"
    with open(path, newline='') as csvfile:
        csvreader = csv.reader(csvfile, delimiter=';')
        for row in csvreader:
            id = row[0].split(";")[0]
            if id == stationId:
                month = row[2].split("-")[1]
                print(month)
                for hour in range(8,32):
                    data.append(row[hour])
                if month == last_month:
                    for quantity in data:
                        suma += int(quantity)
                    if month == "12" and row[2].split("-")[2] == "31":
                        MonthlySum.append(suma)
                    data.clear()
                else:
                    last_month = month
                    MonthlySum.append(suma)
                    suma = 0
                    for quantity in data:
                        suma += int(quantity)
    return MonthlySum