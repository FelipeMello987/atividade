#ESTRUTURA CONDICIONAL SIMPLES
nota = 5

if nota < 6:
    print("sua nota e:", nota)

print("fim")

#ESTRUTURA CONDICIONAL COMPOSTA
nota_final = 7

if nota_final < 6:
    print("reprovado")
else:
    print("aprovado")

print("fim")

#ESTRUTURA CONDICIONAL ENCADEADA
nota_encadeada = 7

if nota_encadeada <= 4:
    print("reprovado")
else:
    if nota_encadeada <= 6:
        print("recuperacao")
    else:
        print("aprovado")

#ESTRUTURA CONDICIONAL ENCADEADA - ELIF
nota_elif = 5

if nota_elif <= 4:
    print("reprovado")
elif nota_elif <= 6:
    print("recuperacao")
else:
    print("aprovado")

