import time


#sistema do menu inicial
def menu():
    print("{{{{{{{{{Thevisitor}}}}}}}}}")
    time.sleep(2)
    print("1.entrar no jogo")
    time.sleep(1)
    print("2.ver os créditos")
    time.sleep(1)
    print("3.sair do jogo")
    opcao = input("qual escolha quer fazer?:")

    if opcao == "1":
        print("entrando no jogo..")
        iniciar_jogo()
        opcoes()
        

    elif opcao == "2":
        print("dev: zero")
        time.sleep(3)
        print("voltando para o menu")
        menu()
        return
    
   

    elif opcao == "3":
        print("saindo do jogo..")
        exit
    else:
        print("essa opção não existe")
        menu()
        return




#sistema do jogo
def iniciar_jogo():
    print("são 6:30 da manhã 15/11/2000, você acorda meio tonto e completamente perdido pela casa, lá fora um calor infernal ecoa pela cidade toda, o jogador então decide ligar a tv para ver oq acontecia pela cidade no jornal")
    time.sleep(1)
    print("Jornalista: olá caros cidadãos, temos alertas para falar para vocês, hoje no dia 15 de novembro o sol acabou sofrendo alterações precárias na sua temperatura, os cientistas ainda não sabem o porque dessa alteração, mais alertaram sobre criaturas chamadas de os visitantes, não sabemos como essas criaturas se comportam ou a aparência delas ou o sintomas para identificar uma, de qualquer forma fiquem de olho na vizinhança, e não deixem estranhos entrarem na sua casa, isso é tudo por enquanto, não saiam de casa e mantenham olhos bem abertos, boa sorte")
    time.sleep(2)
    print("você acha tudo isso muito esquisito, logo então alguém bate na porta")
    time.sleep(2)
    print("toc...toc...toc..")

    print("oque deseja fazer?")
    time.sleep(1)

def opcoes():
    print("1.olhar pelo olho mágico na porta")
    time.sleep(1)
    print("2.olhar a janela na esquerda")
    time.sleep(1)
    print("3.nenhuma dessas opções e avançar de dia")

    escolha = input("qual escolha o jogador quer fazer?:")
    if escolha == "1":
        print("olhando pelo olho mágico...")
        time.sleep(1)
        print("você olha e acaba vendo uma senhora de idade na porta")
        time.sleep(1)
        print("senhora: olá garoto, será que teria espaço para essa velhinha aqui? porfavor estou queimando nesse sol!")
        time.sleep(1)
        decisao = input("deixar ela entrar? sim/não:")
        if decisao == "sim":
            print("o jogador acaba deixando a velhinha entrar")
            time.sleep(1)
            print("senhora: muito obrigado meu filho!")
            time.sleep(1)
            print("aquela senhora acaba indo dormir no banheiro")
            time.sleep(1)
            print("você também foi dormir esperando que o dia seguinte seja melhor")

            




        elif decisao == "não":
            print("senhora: EU NÃO ACREDITO QUE UM GAROTINHO DESSES FARIA ISSO COMIGO")
            time.sleep(1)
            print("aquela senhora parecia brava ou um visitante?")
            time.sleep(1)
            print("você acaba indo dormir esperando que no dia seguinte seja melhor, mesmo tendo zero expectativas")
            
            
            




    elif escolha == "2":
        print("olhando a janela na esquerda... ")
        time.sleep(1)
        print("você apenas vê um pai e uma filha brincando no gramado perto da sua casa")
        time.sleep(1)
        print("voltando para as escolhas")
        opcoes()
        return



    elif escolha == "3":
        print("dia 16/11/2000...")
        time.sleep(1)
        



menu()
#aviso importante, essa build está em desenvolvimento então vocês podem jogar apenas o dia 01, em breve terá mais dias, qualquer bug deixem seus relatos no meu gihub








    







    




    


