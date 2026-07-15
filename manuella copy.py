'''


'''




def fritar_ovo(gema_escolhida):
    print("🍳 como fritar um ovo - simples🍳")
    print("1. aqueça uma frigideira em fogo médio e adicione um pouco de óleo ou manteiga")
    print("2. quebre o ovo na frigideira")
    print("3. acrescente temperos a gosto (sal, pimenta, etc.)")
    print("4. frite por alguns minutos de cada lado, conforme a preferência")
    print("5. retire o ovo da frigideira e sirva")
    print("ovo frito pronto!")

    if gema_escolhida.lower() == 'mole':
        resultado = 'ovo com gema mole pronto' 
    else:
        resultado = 'ovo com gema mexida pronta'
    return resultado



#1. pergunta ao usuário qual gema ele deseja para o ovo
gema_escolhida = input("Escolha a gema do ovo ('mole', 'dura'): ")
#2. executar a função fritar_ovo() com base na escolha do usuário
ovo_pronto = fritar_ovo(gema_escolhida) 
print(f"Resultado: {ovo_pronto}")