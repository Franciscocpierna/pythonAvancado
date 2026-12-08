class Pessoa:

	def __init__(self, nome, idade):
		self.nome = nome
		self.idade = idade

	def __repr__(self):
		return self.nome


def pelo_nome(pessoa):
	return pessoa.nome

def pela_idade(pessoa):
	return pessoa.idade

p1 = Pessoa('Marcos', 28)
p2 = Pessoa('Joao', 30)
p3 = Pessoa('Ana', 25)

pessoas = [p1, p2, p3]

print(sorted(pessoas, key = pelo_nome))
print(sorted(pessoas, key = pela_idade, reverse=True))