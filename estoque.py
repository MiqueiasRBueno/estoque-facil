produtos = []

while True:
    
    cadastro = {}    
   
    while True:
        nome = input('Insira o nome do produto: ').strip()
        if nome == '':
            print('ERRO: Nome não pode ser vazio')
            continue
        cadastro["nome"] = nome
        break
    
    while True:
        texto_preco = input('Insira o preço do produto: R$ ').replace(',', '.')
        try:
            preco_produto = float(texto_preco)
        except ValueError:
            print("ERRO: Digite apenas números.")
            continue
        if preco_produto <= 0:
            print('ERRO: Preço não pode ser menor ou igual a zero.')
            continue
        cadastro["preco"] = preco_produto
        break
    
    while True:
        texto_quantidade = input('Insira a quantidade do produto: ')
        try:
            quantidade_produto = int(texto_quantidade)
        except ValueError:
            print('ERRO: Digite apenas números.')
            continue
        if quantidade_produto < 0:
            print('ERRO: Quantidade não pode ser negativa.')
            continue
        cadastro["quantidade"] = quantidade_produto
        break    
    produtos.append(cadastro)

    sair = ' '
    while sair not in ("SIM", "SAIR"):
        sair = input('Deseja continuar o cadastro de estoque? [SIM para continuar/ SAIR para encerrar]: ').upper().strip()        
    if sair == "SAIR":
        print("Saindo ...")
        break

if len(produtos) == 0:
    print('Nenhum produto cadastrado.')
else:
    print("     === Produtos Cadastrados ===")
    print('     item     preço       quantidade')
    for i, produto in enumerate(produtos, start=1):
        preco_formatado = (f'{produto["preco"]:.2f}')
        if produto["quantidade"] == 0:
            print(f'{i} - {produto["nome"]} .... R$ {preco_formatado.replace('.', ',')} .... {produto["quantidade"]} - SEM ESTOQUE ')
        else:
            print(f'{i} - {produto["nome"]} .... R$ {preco_formatado.replace('.', ',')} ....... {produto["quantidade"]}')
print("="* 35)
print(f'{len(produtos)} produto(s) cadastrado(s)')

encontrados = []
while True:
    termo_busca = input('Digite o nome ou parte do nome do produto: ').strip().lower()
    if termo_busca =='':
        print('ERRO: Termo de busca não pode ser vazio.')
        continue
    for produto in produtos:
        if termo_busca in produto["nome"].lower():
            encontrados.append(produto)
    break
if len(encontrados) == 0:
    print('Nenhum produto encontrado.')
else:
    print("     === Produto Encontrado ===")
    print('     item     preço       quantidade')
    for i, produto in enumerate(encontrados, start=1):
        preco_formatado = (f'{produto["preco"]:.2f}')
        if produto["quantidade"] == 0:
            print(f'{i} - {produto["nome"]} .... R$ {preco_formatado.replace('.', ',')} .... {produto["quantidade"]} - SEM ESTOQUE ')
        else:
            print(f'{i} - {produto["nome"]} .... R$ {preco_formatado.replace('.', ',')} ....... {produto["quantidade"]}')
print("="* 35)
print(f'{len(encontrados)} produto(s) encontrado(s)')
