previsoes = ['Ensolarado', 'Nublado','Chuvoso', 'Tempestade', 'Ensolarado']
print(previsoes)

PREVISAO_FELIZ = 'Ensolarado'

for p in previsoes:
    # print(p)

    if p == PREVISAO_FELIZ:
        print("Dia lindo")
    else:
        print("Quarto escuro")