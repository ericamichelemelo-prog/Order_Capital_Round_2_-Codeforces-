t = int(input())
for _ in range(t):
    n = int(input())
    alturas = list(map(int, input().split()))
    soma_final = 0
    menor_visto = alturas[0]
    for atual in alturas:
        if atual < menor_visto:
            menor_visto = atual
        soma_final += menor_visto
    print(soma_final)