idade = int(input("a idade e: "))

if 16 <= idade < 18:
    print("voto opicional")
elif idade < 16:
    print("voto proibido")
else:
    print("voto obrigatorio")