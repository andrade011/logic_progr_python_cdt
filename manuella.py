'''


'''


def lavar_o_cabelo():
    print('💇‍♀️lavando o cabelo - sistema simples💆‍♀️')
    print('1.molhe o cabelo em água fria ou morna' )
    print('2.aplique uma quantidade suficiente de shampoo na raiz')
    print('3.massageie o couro cabeludo com a ponta dos dedos formando espuma')
    print('4.enxague o cabelo completamente (repita o processo se necessário)')
    print('5.aplique condicionador nas pontas do cabelo e deixe agir de 5 a 10 minutos')
    print('6.enxague o cabelo completamente')
    print('7.seque o cabelo com uma toalha e finalize como desejar')
    print('cabelo lavado com sucesso!')


    if lavar_o_cabelo.lower() == 'cabelo limpo':
        resultado = 'cabelo limpo'
    elif lavar_o_cabelo.lower() == 'cabelo sujo':
        resultado = 'cabelo sujo'
    else:
        resultado = 'cabelo nao lavado'

def cortar_o_cabelo():
    print('💇‍♂️cortando o cabelo - sistema simples💆‍♂️')
    print('1.lave o cabelo muito bem')
    print('2.tire o excesso de água e penteie o cabelo')
    print('3.alinhe os fios e veja a altura e modelo que irá cortar')
    print('4.realize o corte conforme o modelo escolhido')
    print('5.finalize o corte e faça o acabamento desejado')
    print('cabelo cortado com sucesso!')

    if cortar_o_cabelo.lower() == 'cabelo curto':
        resultado = 'cabelo curto cortado'
    elif cortar_o_cabelo.lower() == 'cabelo médio':
        resultado = 'cabelo médio cortado'
    else:
        resultado = 'cabelo nao cortado'
