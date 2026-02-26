import matplotlib.pyplot as plt

def CreatePlot(array,stationId):
    plt.bar(range(1, 13), array)
    plt.xticks(range(1, 13), range(1, 13))
    plt.title(f"Dane ze Stacji [{stationId}] Ciągłych Pomiarów Ruchu drogowego z roku 2024")
    plt.xlabel("Miesiące")
    plt.ylabel("Ilość pojazdów")
    return plt.show()