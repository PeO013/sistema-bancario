import banco2
import pickle
from banco import SistemaBancario
import os

ARQ = 'dados.dat'

def main():
    sb = SistemaBancario()
    try:
        sb.carregar_dados("dados.json")
    except FileNotFoundError:
        print("Arquivo não encontrado. Iniciando novo sistema bancário.")

    while(1):
        # Exibe o menu
        print('--------------------------')
        str1 = ' 1 - Cadastrar cliente\n 2 - Exibir clientes\n 3 - Alterar cliente\n 4 - Excluir cliente\n'
        str2 = ' 5 - Abrir conta\n 6 - Exibir Contas\n 7 - Excluir conta\n'
        str3 = ' 8 - Exibir saldo\n 9 - Realizar depósito\n10 - Realizar saque\n11 - Transferência de valores\n 0 - Sair\n'
        op = input('Bem vindo ao Sistema Bancário - Digite uma opção:\n'+str1+str2+str3)
        print('--------------------------')

        # Opções do menu
        if op == '1':
            sb.cadastrarCliente()
        elif op == '2':
            sb.exibirClientes()
        elif op == '3':    
            sb.alterarCliente()
        elif op == '4':
            sb.excluirCliente()
        elif op == '5':
            sb.abrirConta()
        elif op == '6':
            sb.exibirContas()
        elif op == '7':
            sb.excluirConta()
        elif op == '8':
            sb.exibirSaldo()
        elif op == '9':
            sb.depositar()
        elif op == '10':
            sb.sacar()
        elif op == '11':
            sb.transferir()
        elif op == '0':
                with open("dados.json", "w") as file:
                    sb.salvar_dados("dados.json")
                
                break
        else:
            print('Opção inválida.')

if __name__ == '__main__':
    main()
