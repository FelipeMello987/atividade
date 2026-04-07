#NAO - Terá valor falso quando a proposição for verdadeira e vice-versa
nao_test = (5 != 7)
print(nao_test)

#E - Será verdadeira somente quando todas as preposições forem verdadeiras
e_test1 = (5 == 7)
e_test2 = (4 == 4)

if e_test1 and e_test2:
    print("sao verdadeiros")

#OU - Será verdadeira quando pelo menos uma das preposições for verdadeira

ou_test1 = (5 == 7)
ou_test2 = (4 == 4)

if ou_test1 or ou_test2:
    print("verdadeiro")




