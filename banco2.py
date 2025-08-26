from banco import *
from datetime import date as dt

''' Conta de Investimento'''
class ContaInvestimento(Conta):
    def __init__(self, numero:int, titular:Cliente, saldo=0.0, taxa=1.0, datasBase = []):
        super().__init__(numero, titular, saldo)
        self.__taxa = taxa
        self.__datasBase = datasBase

    def setTaxa(self, taxa):
        self.__taxa = taxa
    
    def getTaxa(self):
        return self.__taxa

    def setDatasBase(self,datasBase):
        self.__datasBase = datasBase
    
    def getDatasBase(self):
        return self.__datasBase
    
    def addDataBase(self, dataBase):
        self.__datasBase.append(dataBase)
    
    def delDataBase(self, dataBase):
        self.__datasBase.remove(dataBase)

''' Sistema Bancário de Investimento'''
class SistemaBancarioInvestimento(SistemaBancario):
    def __init__(self, clientes = [], contas = []):
        super().__init__(clientes, contas)

    def abrirConta(self):
        try:
            num = self.getContas()[-1].getNumero()+1
        except IndexError:
            num = 10000

        cpf = input('Informe o CPF do titular da conta: ')
        c = self.buscarCliente(cpf)
        try:
            tipo = input('Escolha o tipo de conta:\n1 - Corrente\n2 - Investimento\n')
            match tipo:
                case '1':
                    conta = Conta(num, c, 0.0)
                case '2':
                    conta = ContaInvestimento(num, c)
                case _:
                    print('Tipo de conta inválido.')
            self.getContas().append(conta)
            print('Conta criada com sucesso:\nNome do Titular: {}\nNúmero: {}.'.format(c.getNome(), num))
        except TypeError as e:
            print('ERRO: CPF {} não cadastrado.'.format(cpf))
            print('Exceção: '+str(e))

    def depositar(self):
        num =  int(input('Digite o número da conta: '))
        c  = self.buscarConta(num)
        try:
            if self.verificarSenha(c.getTitular()):
                valor =  float(input('Digite o valor do depósito: '))
            if isinstance(c, ContaInvestimento):
                # c.addDataBase((date.today(),valor))
                # apenas para testes
                while(1):
                    try:
                        amd = input('Digite a data do depósito no formato AAAA-MM-DD: ')
                        c.addDataBase((dt.fromisoformat(amd),valor))
                        break
                    except ValueError as e:
                        print(e)
                        print('Formato inválido para a data. Use o formato AAAA-MM-DD.')
            else:
                saldo = c.getSaldo()
                c.setSaldo(saldo+valor)
            print('Depósito realizado.')
        except AttributeError as e:
            print('ERRO: A conta de número {} não existe.'.format(num))
            print('Exceção: '+str(e))

    def exibirSaldo(self):
        num =  int(input('Digite o número da conta: '))
        c  = self.buscarConta(num)
        try:
            if self.verificarSenha(c.getTitular()):
                print('---------------------------')
                print('Titular:\t{}\nConta:\t\t{}\n'.format(c.getTitular().getNome(),c.getNumero()))
                if isinstance(c, ContaInvestimento):
                    print('DATA\t\tDEPÓSITO\t\tVALOR HOJE\n')
                    taxa_diaria = (1+c.getTaxa()/100)**(1/30)
                    saldo = 0
                    for data, valor in c.getDatasBase():
                        dias = dt.today() - data
                        dias = dias.days
                        valor_hoje = valor*(taxa_diaria**dias)
                        saldo += valor_hoje
                        c.setSaldo(saldo)
                        print(f'{data.strftime("%d/%m/%y")}\tR${valor:.2f}\tR${valor_hoje:.2f}')
                print(f'Saldo: R${c.getSaldo():.2f}')
        except AttributeError as e:
            print('ERRO: A conta de número {} não existe.'.format(num))
            print('Exceção: '+str(e))