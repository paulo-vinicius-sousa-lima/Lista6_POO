from datetime import datetime, date
from contato import Contato
from contato_emergencia import ContatoEmergencia
from evento import Evento
from agenda import Agenda

def ler_data(mensagem: str) -> date:
    while True:
        entrada = input(mensagem)
        try:
            return datetime.strptime(entrada, "%d/%m/%Y").date()
        except ValueError:
            print("[Erro] Formato inválido! Use o padrão DD/MM/AAAA.")

def encontrar_contato_por_nome(nome: str):
    for contato in Agenda.contatos():
        if contato.nome.lower() == nome.lower():
            return contato
    return None

def main():
    print("--- Bem-vindo ao Sistema de Agenda Telefônica ---")
    
    while True:
        print("\n================ MENU ================")
        print("1. Criar Contato Comum")
        print("2. Editar Contato")
        print("3. Listar Contatos")
        print("4. Criar Contato de Emergência")
        print("5. Criar Evento")
        print("6. Listar Eventos")
        print("7. Sair")
        print("======================================")
        
        opcao = input("Escolha uma opção: ").strip()
        
        match opcao:
            case "1":
                print("\nNovo Contato Comum")
                nome = input("Nome: ")
                tel = input("Telefone: ")
                data_nasc = ler_data("Data de Nascimento (DD/MM/AAAA): ")
                email = input("E-mail: ")
                
                try:
                    novo_contato = Contato(nome, tel, data_nasc, email)
                    Agenda.contatos().append(novo_contato)
                    print(f"Contato '{nome}' criado com sucesso!")
                except Exception as e:
                    print(f"Erro ao criar contato: {e}")

            case "2":
                print("\nEditar Contato")
                nome_busca = input("Digite o nome exato do contato que deseja editar: ")
                contato = encontrar_contato_por_nome(nome_busca)
                
                if contato:
                    print(f"\nContato encontrado:\n{contato}")
                    print("\nDeixe em branco caso não queira alterar o campo.")
                    
                    novo_nome = input(f"Novo Nome [{contato.nome}]: ").strip()
                    if novo_nome: 
                        contato.nome = novo_nome
                    
                    novo_tel = input(f"Novo Telefone [{contato.telefone}]: ").strip()
                    if novo_tel: 
                        contato.telefone = novo_tel
                    
                    mudar_data = input("Deseja alterar a data de nascimento? (S/N): ").lower()
                    if mudar_data == 's':
                        contato.datanasc = ler_data("Nova Data (DD/MM/AAAA): ")
                        
                    novo_email = input(f"Novo E-mail [{contato.email}]: ").strip()
                    if novo_email: 
                        contato.email = novo_email
                    
                    print("Contato atualizado com sucesso!")
                else:
                    print("[Aviso] Contato não encontrado.")

            case "3":
                print("\nLista de Contatos")
                contatos = Agenda.contatos()
                if not contatos:
                    print("Nenhum contato cadastrado.")
                else:
                    for i, c in enumerate(contatos, start=1):
                        print(f"\n--- Contato {i} ---")
                        print(c)

            case "4":
                print("\nNovo Contato de Emergência")
                nome = input("Nome: ")
                tel = input("Telefone: ")
                data_nasc = ler_data("Data de Nascimento (DD/MM/AAAA): ")
                email = input("E-mail: ")
                
                prioridade_input = input("É um contato de alta prioridade? (S/N): ").strip().lower()
                prioridade = False if prioridade_input == 'n' else True
                
                try:
                    novo_emergencia = ContatoEmergencia(nome, tel, data_nasc, email, prioridade)
                    Agenda.contatos().append(novo_emergencia)
                    print(f"Contato de Emergência '{nome}' adicionado!")
                except Exception as e:
                    print(f"[Erro]: {e}")

            case "5":
                print("\nNovo Evento")
                if not Agenda.contatos():
                    print("[Aviso] Você precisa cadastrar pelo menos um contato antes de criar um evento.")
                    continue
                    
                descricao = input("Descrição do evento: ")
                data_ini = ler_data("Data de Início (DD/MM/AAAA): ")
                data_fim = ler_data("Data de Término (DD/MM/AAAA): ")
                
                nome_contato = input("Nome do contato associado a este evento: ")
                contato_associado = encontrar_contato_por_nome(nome_contato)
                
                if contato_associado:
                    novo_evento = Evento(descricao, data_ini, data_fim, contato_associado)
                    Agenda.eventos().append(novo_evento)
                    print(f"Evento '{descricao}' agendado com sucesso!")
                else:
                    print("[Erro] Não foi possível criar o evento: Contato associado não encontrado.")

            case "6":
                print("\nLista de Eventos")
                eventos = Agenda.eventos()
                if not eventos:
                    print("Nenhum evento agendado.")
                else:
                    for i, ev in enumerate(eventos, start=1):
                        print(f"\n--- Evento {i} ---")
                        print(ev.get_informacoes())

            case "7":
                print("\nSaindo do sistema...")
                print(f"Total de eventos criados nesta sessão: {Evento.get_total_eventos()}")
                print("Até logo!")
                break

            case _:
                print("[Opção Inválida] Por favor, escolha um número de 1 a 7.")

if __name__ == "__main__":
    main()