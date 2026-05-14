# print("ola,mundo!")

# # variaveis
# string - variavel de texto (str)
# # int - variavel de numeros inteiro
# # float - variavel de numero decimal

# # idade = 23
# # nome = "hipolito"
# # media = 9.5

# print("olá,",nome,"voce tem",idade,"e tirou",media,"de media.")


# name = str
# ida = int
# profissao = str

# name = input("qual o seu nome ")
# ida = int(input("qual é a sua idade "))
# profissao = input("qual é sua profissao ")

# print"O/A, name,"tem", ida," e trabalha com/como" , profissao)

# #soma = +
# #subtracao = -
# #multiplicacao = *
# #divisao = /

# alunos = [' maria clara','marcos','gabriella']

# print(alunos)

# supermercado = ['arroz','feijao','acucar','leite','bicoito','carne','frango']

# supermercado[8] = "salsicha"

# supermercado.append("salgadinho")

# supermercado.insert(4,"salgadinho")

# del supermercado[1]

# itemremovido = supermercado.pop()

# #print("o item é" + supermercado[-4])
# #print (supermercado)
# # print(itemremovido)

# frase = "progrmação é legal"
# len (frase) 

# frase1 = "programando em python"
# print(frase1[5])

# email = "maria.gmail"
# print(email.find("@"))
# # print(email.count("a"))

# nome = "maria \t"
# sobrenome = "clara"
# print(nome + sobrenome)
# print(nome *5)

# batata = 3
# print("eu tenho " + str(batata) + "batatas.")

# # exemplo = "Bom feriado de Páscoa!"
# # espacos = exemplo.split()
# # print(espacos[1])

# lista = []
# num1 = int(input("digite um numero inteiro"))
# num2 = int(input("digite um segundo numero inteiro"))
# num3 = int(input("digite um terceiro numero inteiro"))

# texto1 = str(num1)
# texto2 = str(num2)
# texto3 = str(num3)

# lista.append(texto1)
# lista.append(texto2)
# lista.append(texto3)

# lista.sort()

# print(lista)

# timeXpessoas = [["palmeras","sao paulo","santos"],["maria","joao","gabi"]]

# #and = e / or = ou


#  matematica = float(input("digite a nota de matematica:"))
#  portugues = float(input("digite a nota de portugues"))

#  media = (matematica + portugues)/2


# if media >= 6:
#         print("aluno aprovado")
# elif media 5 < media < 6:
#         print("conselho")
# else:
#             print(" reprovado")

# for num in range(1,15):
#     print(num)

# for letras in "estudantes":
#     print(letras)

# soma = 0
# numeros = range(1,1000)
# i = 0

# while soma < 100:
#     soma += numeros[i]
#     i += 1

# # print(soma)

# saldo = 500.0
# rodando = True

# print("bem-vindo!")

# while rodando:
#     print("seu saldo atual é: R$", saldo)

#     print("menu")
#     print("1. depositar")
#     print("2. sacar")
#     print("3. sair")

#     opcao = input("escolha uma opção: ")

#     if opcao == "1":
#         print("faça seu deposito!")
#         valor_deposito = float(input(" qual valor deseja depositar!"))

#         saldo += valor_depositado
#         print("deposito realizado com sucesso!")
#         print("novo saldo:R$", saldo)

#     elif opcao == "2":
#         print(" faça seu saque!")
#         valor_saque = float(input("qual o valor deseja sacar:"))
#         if valor_saque <= saldo:
#             saldo -= valor_saque
#             print(" saque realizado com sucesso!")  
#             print(" seu novo saldo é:R$", saldo)
            
#         else:
#             print("nao foi possivel realizar o saque, saldo insuficiente.")  

#     elif opcao == "3":
#         print("obrigado por usar nosso sistema! até a proxima!")
#         rodando = false
#     else:
#          print("opcao invalida! tente novamente.")

# dados = {'chave1':'valor 1','chave2':'valor 2' }

# dicionario = {'nome':'fulano','idade':'14','cidade':'fortaleza'}

# print(dicionario['idade'])

# sistema = {'senha':45236,'emails':["fulano@email","clara@rodrguess","maria@abc"]}
# print(sistema['emails'][1])

# sistema['emails'][0].upper()
# print(sistema['emails'][0])

# dic = {}

# dic['animal'] = 'elefante'
# dic['quantidade'] = 5
# dic['espaço'] = 'santuario'
# dic['filial'] = 'sao paulo'
# #print(dic)

# print(dic.keys())
# print(dic.values())
# print(dic.items())

# nomeusuario = input("qual é o seu nome")

# def boas_vindas():
#     print(f"bem-vindo(a){nomeusuario} ao nosso sistema!")

# boas_vindas()

# def velocidade(distancia,tempo):
#     print(distancia/tempo)
# velocidade(100,40)

# a = 5
# b = 2
# c = 14

# def retorno(a,b,c):
#     if a < b:
#         return b
#     elif a > b:
#         return a
#     elif b > a:
#         return b
#     elif b < a:
#         return a
#     elif c < a:
#         return c
#     elif c < b:
#         return c
#     else:
#         return c
    
# print(f"o menor valor entre {a},{b},{c} é", retorno(a,b,c))

# def acai_preparo(*ingredientes, tamanho = "medio"):
#     print(f"\n preparando um açai tamanho {tamanho} com ingredientes: ")
#     for ingrediente in ingredientes:
#         print("-", ingrediente)

# acai_preparo("banana","granola")
# acai_preparo("morango","leite em pó")
# acai_preparo(tamanho = "pequeno")

# def menor(lista):
#     menorvalor = lista[0]
#     for x in lista:
#         if(x < menorvalor):
#             menorvalor = x
#         return menorvalor
# def maior(lista):
#     maiorvalor = lista[0]   
#     for x in lista:
#         if(x > maiorvalor):
#             maiorvalor = x
#     return maiorvalor
# def maioremenor(lista):
#     print("menor:", menor(lista))
#     print("maior:", maior(lista))

# maioremenor([4,6,9,3,14,10,5])

def dobralencol(lencol,gaveta):
    if lencol < gaveta:
        return 0
    else:
        return 1 + dobralencol(lencol/2, gaveta)
    
dobralencol(200,25)    g