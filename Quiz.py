print("-----Bem vindo ao Quiz do Galo!-----")
print("Está pronto para começar o Quiz? Sim/Não ")
resultado= input("Resposta: ")
if resultado == "Sim" or resultado == "sim" or resultado == "S" or resultado == "s" :
     print ("Então vamos começar! ")
else:
     print("Então fica para a próxima!")
     quit()

acertos = 0
erros = 0
      
print("Em que ano o galo conquistou a tríplice coroa? \n (A) 2021 \n (B) 2000 \n (C) 2020 \n (D) 1990 \n")
ano_galo = input("Resposta: ").strip().upper()
if ano_galo == "A" :
     print ("Acertou!")
     acertos = acertos + 1
else:
     print("Errou!")
     erros = erros + 1
     print("A resposta correta é a (A) 2021")

print("Qual é o maior artilheiro da história do atlético? \n (A) Hulk \n (B) Dadá maravilha \n (C) Reinaldo \n (D) Ronaldinho gaúcho \n "  )
artilheiro = input(" Resposta: ").strip().upper()
if artilheiro == "C" :
     print("Acertou!")
     acertos = acertos + 1
else:
     print("Errou!")
     erros = erros + 1
     print("A resposta correta é a (C) Reinaldo ")

print("Quem marcou o primeiro gol do atlético-mg? \n (A) Reinaldo \n (B) Dadá maravilha \n (C) Aníbal machado \n (D) Said \n ")
primeiro_gol = input(" Resposta: ").strip().upper()
if primeiro_gol == "C" :
     print("Acertou!")
     acertos = acertos + 1
else:
    print("Errou!")
    erros = erros + 1
    print("A resposta correta é a (C) Aníbal machado ")

print("Em que ano que o galo ganhou a libertadores? \n (A) 2024 \n (B) 2001 \n (C) 2014 \n (D) 2013 \n ")
libertadores = input("Resposta: ").strip().upper()
if libertadores == "D" :
     print("Acertou!")
     acertos = acertos + 1
else:
     print("Errou!")
     erros = erros + 1
     print("A resposta correta é a (D) 2013 ")
     

print("Em que ano que o galo ganhou à primeira Copa do Brasil? \n (A) 2023 \n (B) 2000 \n (C) 2014 \n (D) 2012 \n ")
copa_do_brasil = input("Resposta: ").strip().upper()
if copa_do_brasil == "C" :
     print("Acertou!")
     acertos = acertos + 1
else:
     print("Errou!")
     erros = erros + 1
     print("A resposta correta é a (C) 2014 ")

print(f"O Quiz acabou ... você acertou {acertos}/5 questões e errou {erros}/5 questões" )

