from DataScraper import GetStationId,GetStationMonthData,GetStationHourData
from Plot import CreateHourPlot,CreateMonthPlot




print("Możliwe stacje: " + " ".join(GetStationId()[1:]))
decide = input("Choose station ID: ")

while decide not in GetStationId():
    print(f"Brak stacji {decide}, podaj inną.")
    decide = input("Wybierz ID stacji: ")

print("1. Miesięczne statystyki\n2. Godzinowe statystyki")
decide_mode = input("Wybierz wizualizacje danych stacji: ")

while decide_mode not in ["1", "2"]:
    print("Nie wybrano poprawnej opcji")
    decide_mode = input("Wybierz wizualizacje danych stacji: ")

if decide_mode == "1":
    CreateMonthPlot(GetStationMonthData(decide), decide)
elif decide_mode == "2":
    CreateHourPlot(GetStationHourData(decide),decide)




