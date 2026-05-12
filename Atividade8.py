n1 = input("Digite o seu nome completo: ")
n2 = input("Digite o segundo nome completo: ")

pt1 = n1.split()
pt2 = n2.split()

primeiro_nome1 = pt1[0]
sobrenome1 = pt2[-1]

primeiro_nome2 = pt2[0]
sobrenome2 = pt2[-1]

novo_nome = primeiro_nome1 + " " + sobrenome2
novo_nome2 = primeiro_nome2 + " " + sobrenome1

print(novo_nome)
print(novo_nome2)