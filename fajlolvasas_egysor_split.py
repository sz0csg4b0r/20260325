beolvasas = open('adat.txt', encoding='utf8')
elsosor = beolvasas.readline()
masodiksor = beolvasas.readline()
harmadiksor = beolvasas.readline()

diak_neve = elsosor.split(':')
print(diak_neve)
