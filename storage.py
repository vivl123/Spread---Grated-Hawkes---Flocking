import csv

def save_results(poisson_counts,hawes_counts,filename):
    if len(poisson_counts) != len(hawes_counts):
        raise ValueError("Количество запусков должны совпадать")
    with open(filename , "w", newline = "",encoding ="utf-8-sig" ) as file:
        writer = csv.writer(file ,delimiter= ";")
        writer.writerow([
            "Запуск",
            "Событий Пуассона",
            "Событий Хоукса"
        ])
        for i in range(len(poisson_counts)):
            writer.writerow([i+1,poisson_counts[i],hawes_counts[i]])


def  load_results(filename):
    poisson_counts = []
    hawkes_counts = []
    with open(filename, 'r',encoding= "utf-8-sig",newline="") as file:
        reader = csv.DictReader(file ,delimiter=";")
        for row in reader:
            poisson_counts.append((int(row["Событий Пуассона"])))
            hawkes_counts.append((int(row["Событий Хоукса"])))

        return poisson_counts,hawkes_counts