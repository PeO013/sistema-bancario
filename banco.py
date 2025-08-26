from hashlib import sha256
import pickle as p
import json
import os

'''
Classe Cliente
'''
class Cliente:
    def __init__(self, nome, cpf, senha):
        self.__nome = nome
        self.__cpf = cpf
        self.__senha = senha
  
    def to_dict(self):
        return {
            "nome": self.__nome,
            "cpf": self.__cpf,
            "senha": self.__senha
        }

    def setNome(self,nome):
        self.__nome = nome

    def getNome(self):
        return self.__nome

    def setCpf(self,cpf):
        self.__cpf = cpf

    def getCpf(self):
        return self.__cpf

    def setSenha(self,senha):
        self.__senha = senha

    def getSenha(self):
        return self.__senha

'''
Classe Conta
'''
class Conta:
    def __init__(self, numero, titular:Cliente, saldo):
        self.__numero = numero
        if not isinstance(titular, Cliente):
            raise TypeError('O titular deve ser um objeto da classe Cliente.')
        self.__titular = titular
        self.__saldo = saldo

    def to_dict(self):
        return {
            "numero": self.__numero,
            "titular": self.__titular.to_dict(),
            "saldo": self.__saldo
        }

    def setNumero(self,numero):
        self.__numero = numero

    def getNumero(self):
        return self.__numero

    def setTitular(self, titular):
        if not isinstance(titular, Cliente):
            raise TypeError('O titular deve ser um objeto da classe Cliente.')
        self.__titular = titular
            
    def getTitular(self):
        return self.__titular

    def setSaldo(self, saldo):
        self.__saldo = saldo
    
    def getSaldo(self):
        return self.__saldo

'''
Sistema Bancário
'''

class SistemaBancario:
    def __init__(self, clientes=[], contas=[]):
        self.__clientes = clientes
        self.__contas = contas

    def salvar_dados(self, filename="dados.json"):
        dir_path = os.path.dirname(os.path.realpath(__file__))
        file_path = os.path.join(dir_path, filename)
        
        data = {
            "clientes": [cliente.to_dict() for cliente in self.__clientes],
            "contas": [conta.to_dict() for conta in self.__contas]
        }
        
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
        print("Dados salvos")

    def carregar_dados(self, filename="dados.json"):
        dir_path = os.path.dirname(os.path.realpath(__file__))
        file_path = os.path.join(dir_path, filename)
        
        with open(file_path, 'r') as file:
            data = json.load(file)
            self.__clientes = [Cliente(**cliente) for cliente in data["clientes"]]
            self.__contas = [Conta(cliente["numero"], Cliente(**cliente["titular"]), cliente["saldo"])
                             for cliente in data["contas"]]
        print("Dados carregados")


    def getContas(self):
        return self.__contas
    
    def buscarCliente(self, cpf):
        for c in self.__clientes:
            if c.getCpf() == cpf:
                return c

    def cadastrarCliente(self):
        nome = input("Digite o nome do cliente: ")
        cpf = input("Digite o CPF do cliente: ")
        c = self.buscarCliente(cpf)
        if isinstance(c, Cliente):
            print('ERRO: Já existe um cliente cadastrado com o CPF {}.'.format(cpf))
            return
        senha_str = input("Peça para o cliente digitar a senha: ")
        senha_byte = senha_str.encode()
        senha = sha256(senha_byte)
        c = Cliente(nome, cpf, senha.hexdigest())
        self.__clientes.append(c)
        print('Cliente cadastrado.')

        try:
            with open('dados.txt', 'r+b') as arq:
                txt = arq.read()
                # arq.write(f'{c.getNome()} {c.getCpf()} {c.getSenha()}')
                # arq.write(c)
                p.dump(self.__clientes, arq)
        except FileNotFoundError:
            with open('dados.txt', 'wb') as arq:
                #arq.write(f'{c.getNome()} {c.getCpf()} {c.getSenha()}')
                p.dump(self.__clientes, arq)


        

    def exibirClientes(self):
        print('--------------------------\nCPF\tNOME\n--------------------------')
        for c in self.__clientes:
            print('{}\t{}\n'.format(c.getCpf(), c.getNome()))

    def alterarCliente(self):
        cpf = input('Digite o CPF do cliente a ser alterado: ')
        c = self.buscarCliente(cpf)
        try:
            print('--------------------------\nCPF\tNOME\n--------------------------')
            print('{}\t{}\n'.format(c.getCpf(), c.getNome()))
            while(1):
                op = input('Qual informação você deseja alterar:\n1 - Nome\n2 - CPF\n3 - Senha\n0 - Sair\n')
                if op == '1':
                    nome = input('Digite um novo nome: ')
                    c.setNome(nome)
                elif op == '2':
                    cpf = input('Digite um novo CPF: ')
                    c.setCpf(cpf)
                elif op == '3':
                    senha = sha256(input('Digite uma nova senha: ').encode())
                    c.setSenha(senha)
                elif op == '0':
                    print('Alterações realizadas.')
                    break
                else:
                    print('Opção inválida.')
        except AttributeError as e:
            print('ERRO: CPF {} não cadastrado.'.format(cpf))
            print('Exceção: '+str(e))
    
    def excluirCliente(self):
        cpf = input('Digite o CPF do cliente a ser excluído: ')
        c = self.buscarCliente(cpf)
        try:
            self.__clientes.remove(c)
            print('Cliente excluído.')
        except ValueError as e:
            print('ERRO: CPF {} não cadastrado.'.format(cpf))
            print('Exceção: '+str(e))

    def abrirConta(self):
        try:
            num = self.__contas[-1].getNumero()+1
        except IndexError:
            num = 10000
        
        cpf = input('Informe o CPF do titular da conta: ')
        c = self.buscarCliente(cpf)
        try:
            conta = Conta(num, c, 0.0)
            self.__contas.append(conta)
            print('Conta criada com sucesso:\nNome do Titular: {}\nNúmero: {}.'.format(c.getNome(), num))
        except TypeError as e:
            print('ERRO: CPF {} não cadastrado.'.format(cpf))
            print('Exceção: '+str(e))

    def buscarConta(self, num):
        for c in self.__contas:
            if c.getNumero() == num:
                return c

    def exibirContas(self):
        print('Titular\t\tNum. da Conta')
        for c in self.__contas:
            print('{}\t\t{}'.format(c.getTitular().getNome(), c.getNumero()))

    def excluirConta(self):
        num = int(input('Digite o número do conta a ser excluída: '))
        c = self.buscarConta(num)
        try:
            self.__contas.remove(c)
            print('Conta excluída.')
        except ValueError as e:
            print('ERRO: A conta de número {} não existe.'.format(num))
            print('Exceção: '+str(e))
    
    def verificarSenha(self, cliente, num_tent=3):
        for i in range(num_tent):
            senha = sha256(input('Digite a senha: ').encode())
            if cliente.getSenha() == senha.hexdigest():
                return True
            else:
                print('ERRO: senha incorreta. Tentativa {} de {}.'.format(i+1, num_tent))

    def exibirSaldo(self):
        num =  int(input('Digite o número da conta: '))
        c  = self.buscarConta(num)
        try:
            if self.verificarSenha(c.getTitular()):
                print('---------------------------')
                print('Titular:\t{}\nConta:\t\t{}\nSaldo: \t\tR$ {:.2f}\n'.format(c.getTitular().getNome(),c.getNumero(),c.getSaldo()))
        except AttributeError as e:
            print('ERRO: A conta de número {} não existe.'.format(num))
            print('Exceção: '+str(e))
    
    def depositar(self):
        num =  int(input('Digite o número da conta: '))
        c  = self.buscarConta(num)
        try:
            if self.verificarSenha(c.getTitular()):
                valor =  float(input('Digite o valor do depósito: '))
                saldo = c.getSaldo()
                c.setSaldo(saldo+valor)
                print('Depósito realizado.')
        except AttributeError as e:
            print('ERRO: A conta de número {} não existe.'.format(num))
            print('Exceção: '+str(e))
    
    def sacar(self):
        num =  int(input('Digite o número da conta: '))
        c  = self.buscarConta(num)
        try:
            if self.verificarSenha(c.getTitular()):
                valor =  float(input('Digite o valor do saque: '))
                saldo = c.getSaldo()
                if saldo >= valor:
                    c.setSaldo(saldo-valor)
                    print('Saque realizado.')
                else:
                    print('Saldo insuficiente.')
        except AttributeError as e:
            print('ERRO: A conta de número {} não existe.'.format(num))
            print('Exceção: '+str(e))

    def transferir(self):
        num =  int(input('Digite o número da conta de origem: '))
        c  = self.buscarConta(num)
        try:
            if self.verificarSenha(c.getTitular()):
                n_dest =  int(input('Digite o número da conta de destino: '))
                c_dest  = self.buscarConta(n_dest)
                saldo_dest = c_dest.getSaldo()
                valor =  float(input('Digite o valor da transferência: '))
                saldo = c.getSaldo()
                if saldo >= valor:
                    c.setSaldo(saldo-valor)
                    c_dest.setSaldo(saldo_dest+valor)
                    print('Transferência realizada.')
                else:
                    print('Saldo insuficiente.')
        except AttributeError as e:
            if 'getTitular' in str(e):
                conta = 'origem'
                n = num
            elif 'getSaldo' in str(e):
                conta = 'destino'
                n = n_dest
            print('ERRO: A conta de {} de número {} não existe.'.format(conta, n))
            print('Exceção: '+str(e))
