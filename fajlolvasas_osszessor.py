beolvasas = open('adat.txt', encoding='utf8')

sor = beolvasas.readline()
while sor != "":
    sor = sor.strip()  # \n
    print(sor)
    sor = beolvasas.readline()

