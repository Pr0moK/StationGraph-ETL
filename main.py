from DataScraper import GetStationId,GetStationData
from Plot import CreatePlot


print("Możliwe stacje: " + " ".join(GetStationId()[1:]))
decide = input("Choose station ID: ")

while decide not in GetStationId():
    print(f"Brak stacji {decide}, podaj inną.")
    decide = input("Wybierz ID stacji: ")
CreatePlot(GetStationData(decide),decide)



