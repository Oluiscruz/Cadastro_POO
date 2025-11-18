from main import *

# Interface:
def main():
    system = SystemAuth()

    while True:
        print(f'\n --- SISTEMA DE ACESSO ---')
        print(f'1. Cadastro')
        print(f'2. Login')
        print(f'3. Sair')

        op = int(input('Escolha uma opção de 1 à 3: '))

        if op == 1:
            user = input(f'\nInforme um nome: ')
            psd = input(f'Informe uma senha com 6 ou mais caracteres: ')
            system.sign_up(user, psd)

        elif op == 2:
            user = input(f'\nUsuário: ')
            psd = input(f'Senha: ')
            system.sign_in(user, psd)

        elif op == 3:
            print('\nPrograma finalizado!')
            break

        else:
            print('\nOpção inválida!')


if __name__ == '__main__':
    main()
