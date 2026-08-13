print("Quiz - Qual sua casa em Hogwarts")
l_a = 0
l_b = 0
l_c = 0
l_d = 0
resposta = input("Deseja começar? \n 1 - Para sim \n 2 - para não \n Resposta: ")
if(resposta != "1"):
    quit()
    
print("Começando...")
print("______________________________________________________________")
print("Quais das características odeia?\n")
print("A) Covardia.")
print("B) Ingratidão.")
print("C) Ignorância.")
print("D) Fraqueza.")
r1 = input("Qual alternativa se identifica melhor? ")
if(r1 == "A" or r1 == "a"):
    l_a += 1
elif(r1 == "B" or r1 == "b"):
    l_b += 1
elif(r1 == "C" or r1 == "c"):
    l_c += 1
elif(r1 == "D" or r1 == "d"):
    l_d += 1
print("______________________________________________________________")
print("O que você faz se vir alguém sendo injustiçado?")
print("A) Enfrento o agressor na hora.")
print("B) Conforto a vítima e procuro ajudar com calma.")
print("C) Reúno provas para expor a injustiça com lógica.")
print("D) Fico observando para ver se posso usar isso a meu favor depois.")
r2 = input("Qual alternativa se identifica melhor? ")
if(r2 == "A" or r2 == "a"):
    l_a += 1
elif(r2 == "B" or r2 == "b"):
    l_b += 1
elif(r2 == "C" or r2 == "c"):
    l_c += 1
elif(r2 == "D" or r2 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Qual dessas frases é a sua?")
print("A) Ação vale mais que palavras.")
print("B) União e paciência vencem tudo.")
print("C) Conhecimento é poder.")
print("D) O fim justifica os meios.")
r3 = input("Qual alternativa se identifica melhor? ")
if(r3 == "A" or r3 == "a"):
    l_a += 1
elif(r3 == "B" or r3 == "b"):
    l_b += 1
elif(r3 == "C" or r3 == "c"):
    l_c += 1
elif(r3 == "D" or r3 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Numa luta, você:")
print("A) Parte pra cima sem pensar.")
print("B) Tenta negociar ou evitar o conflito.")
print("C) Analisa o adversário e cria uma estratégia.")
print("D) Usa o ambiente e truques para vencer.")
r4 = input("Qual alternativa se identifica melhor? ")
if(r4 == "A" or r4 == "a"):
    l_a += 1
elif(r4 == "B" or r4 == "b"):
    l_b += 1
elif(r4 == "C" or r4 == "c"):
    l_c += 1
elif(r4 == "D" or r4 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Seu maior defeito é:")
print("A) Ser teimoso e cabeça-dura.")
print("B) Ser bonzinho demais e deixar os outros passarem por cima.")
print("C) Ser frio e distante das emoções.")
print("D) Ser manipulador quando quer algo.")
r5 = input("Qual alternativa se identifica melhor? ")
if(r5 == "A" or r5 == "a"):
    l_a += 1
elif(r5 == "B" or r5 == "b"):
    l_b += 1
elif(r5 == "C" or r5 == "c"):
    l_c += 1
elif(r5 == "D" or r5 == "d"):
    l_d += 1
print("______________________________________________________________")
print("O que você busca na vida?")
print("A) Aventura e glória.")
print("B) Harmonia e amigos verdadeiros.")
print("C) Sabedoria e respostas para tudo.")
print("D) Poder e sucesso acima da média.")
r6 = input("Qual alternativa se identifica melhor? ")
if(r6 == "A" or r6 == "a"):
    l_a += 1
elif(r6 == "B" or r6 == "b"):
    l_b += 1
elif(r6 == "C" or r6 == "c"):
    l_c += 1
elif(r6 == "D" or r6 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Você prefere um chefe/líder que seja:")
print("A) Corajoso e que vá na frente.")
print("B) Justo e que ouça a todos.")
print("C) Inteligente e que saiba planejar.")
print("D) Ambicioso e que exija o melhor.")
r7 = input("Qual alternativa se identifica melhor? ")
if(r7 == "A" or r7 == "a"):
    l_a += 1
elif(r7 == "B" or r7 == "b"):
    l_b += 1
elif(r7 == "C" or r7 == "c"):
    l_c += 1
elif(r7 == "D" or r7 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Como você resolve um problema difícil?")
print("A) Testando tentativa e erro até dar certo.")
print("B) Pedindo ajuda a alguém de confiança.")
print("C) Pesquisando e estudando sobre o assunto.")
print("D) Dando um jeitinho ou encontrando uma brecha.")
r8 = input("Qual alternativa se identifica melhor? ")
if(r8 == "A" or r8 == "a"):
    l_a += 1
elif(r8 == "B" or r8 == "b"):
    l_b += 1
elif(r8 == "C" or r8 == "c"):
    l_c += 1
elif(r8 == "D" or r8 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Qual matéria você detestaria?")
print("A) História da Magia (muito parada, sem ação).")
print("B) Defesa Contra as Artes das Trevas (muito agressiva).")
print("C) Adivinhação (achismo sem base lógica).")
print("D) Trato das Criaturas (muito trabalho e pouco retorno).")
r9 = input("Qual alternativa se identifica melhor? ")
if(r9 == "A" or r9 == "a"):
    l_a += 1
elif(r9 == "B" or r9 == "b"):
    l_b += 1
elif(r9 == "C" or r9 == "c"):
    l_c += 1
elif(r9 == "D" or r9 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Se o Chapéu Seletor hesitasse entre duas casas, você diria:")
print("A) Me coloca onde eu possa provar meu valor!")
print("B) Me coloca onde eu possa fazer amigos.")
print("C) Me coloca onde eu possa aprender mais.")
print("D) Me coloca onde eu possa me destacar.")
r10 = input("Qual alternativa se identifica melhor? ")
if(r10 == "A" or r10 == "a"):
    l_a += 1
elif(r10 == "B" or r10 == "b"):
    l_b += 1
elif(r10 == "C" or r10 == "c"):
    l_c += 1
elif(r10 == "D" or r10 == "d"):
    l_d += 1
print("______________________________________________________________")
print("Carregando o resultado....")
print("\n\n\n\n\n\n")
print("--------------------------RESULTADO---------------------------")
if(l_a > l_b and l_a > l_c and l_a > l_d):
    print("GRIFINÓRIA (Coragem, ousadia e nervos de aço).")
elif(l_a < l_b and l_b > l_c and l_b > l_d):
    print("LUFA-LUFA (Lealdade, paciência e um coração gigante).")
elif(l_c > l_b and l_a < l_c and l_c > l_d):
    print("CORVINAL (Raciocínio, criatividade e sede de conhecimento).")
elif(l_d > l_b and l_d > l_c and l_a < l_d):
    print("SONSERINA (Ambição, astúcia e determinação feroz).")