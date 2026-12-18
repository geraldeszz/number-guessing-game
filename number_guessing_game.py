from random import randint

secret_number = randint(1, 100)

for attempt in range(7):
    user_input = input('TENTE ADIVINHAR O NUMERO: ')

    try:
        user_number = int(user_input)
    except ValueError:
        print('Você não digitou um número. Por favor tente outra vez.')
        continue

    if secret_number < user_number:
        print(f'O número sorteado é menor que {user_number}')
        print(f'você ainda tem {6 - attempt} chances')
    elif secret_number > user_number:
        print(f'O número sorteado é maior que {user_number}')
        print(f'você ainda tem {6 - attempt} chances')
    else:
        print('Parabéns, você acertou o resultado')
        break
else:
    print(f'Suas chances acabaram. o número sorteado era: {secret_number}')
