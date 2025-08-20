import csv
chioce_1 = "scratch"
chioce_2 = "c"
chioce_3 = "python"
first_chioce = chioce_1.upper()
second_chioce = chioce_1.upper()
third_chioce = chioce_1.upper()
with open("favourites.csv", "r") as file:
    reader = csv.DictReader(file)
    scratch,c,python = 0,0,0
    for row in reader:
        favourite = row["language"]
        if favourite == "scratch":
            scratch+= 1
        elif favourite == "c":
            c+= 1
        elif favourite == "python":
            python+= 1
#print(f"scratch:{python}")