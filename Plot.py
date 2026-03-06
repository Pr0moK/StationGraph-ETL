import matplotlib.pyplot as plt

def CreateMonthPlot(array,stationId):
    plt.bar(range(1, 13), array)
    plt.xticks(range(1, 13), range(1, 13))
    plt.title(f"Dane ze Stacji [{stationId}] Ciągłych Pomiarów Ruchu drogowego z roku 2024")
    plt.xlabel("Miesiące")
    plt.ylabel("Ilość pojazdów")
    return plt.show()

def CreateHourPlot(array,stationId):
    plt.bar(range(1, 25), array)
    plt.xticks(range(1, 25), range(1, 25))
    plt.title(f"Dane ze Stacji [{stationId}] Ciągłych Pomiarów Ruchu drogowego z roku 2024")
    plt.xlabel("Godziny")
    plt.ylabel("Ilość pojazdów")
    return plt.show()