def escreva(mensagem):
    print(f'{mensagem}')

def leia(mensagem):
    string = (input(mensagem))
    return string

def leia_frase(mensagem):
    string = (str(input(mensagem)))
    return string

def leia_numero(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            return valor
        except ValueError:
            print("🐍: Por favor, digite apenas números.")


def leia_numero_inteiro(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            return valor
        except ValueError:
            print("🐍: Por favor, digite apenas números inteiros.")

def simounao():
    while True:
        usuario = input('Quer continuar? SIM OU NAO: ').strip().upper()
        if usuario == 'SIM':
            return True
        elif usuario == 'NAO':
            return False
        else:
            print('🐍: Digite apenas SIM ou NAO.')

def rodaratenao():
    while True:
        if simounao():
         escreva('Continuando...')
        else:
          escreva('Encerrando...')
          break

def escolha_do_usuario():
    usuario = input('Quer continuar? SIM OU NAO: ').strip().upper()
    if usuario == 'SIM':
            return True
    elif usuario == 'NAO':
            return False
    else:
            print('🐍: Digite apenas SIM ou NAO.')

