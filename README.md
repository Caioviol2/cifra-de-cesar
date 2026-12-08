# Cifra de César

Programa de terminal em Python que codifica e decodifica mensagens com a **Cifra de César**, uma das técnicas de criptografia mais antigas que existem.

## Como funciona

Cada letra da mensagem é trocada pela letra que está um número fixo de posições à frente no alfabeto. Esse número é a **chave**.

Com a chave 3, por exemplo:

```
a b c d e ... x y z
d e f g h ... a b c
```

`ola mundo` vira `rod pxqgr`.

Espaços, números, pontuação e letras acentuadas não são alterados, e maiúsculas continuam maiúsculas.

## Funcionalidades

- **Codificar** uma mensagem com uma chave de 1 a 25
- **Decodificar** uma mensagem quando se conhece a chave
- **Quebrar** uma mensagem sem saber a chave, testando todas as 25 possibilidades (ataque de força bruta)

## Como executar

Precisa apenas do Python 3, sem bibliotecas extras.

```bash
python cifra.py
```

Exemplo:

```
=== Cifra de César ===

1 - Codificar mensagem
2 - Decodificar mensagem
3 - Quebrar mensagem (testar todas as chaves)
0 - Sair
Escolha: 1
Mensagem: Ola Mundo
Chave (1 a 25): 3
Codificada: Rod Pxqgr
```

## Sobre a disciplina

Este projeto nasceu de uma lista de exercícios da disciplina de **Algoritmos Computacionais**. A cifra é um bom exercício de algoritmos porque usa só o básico: percorrer uma string com `for`, achar posições em uma sequência, fazer contas com o operador `%`, montar uma string nova e validar a entrada do usuário com `while`. Também é o mesmo nível de recursos usado no [jogo 2048](https://github.com/Caioviol2/jogo-2048), o trabalho integrador da mesma disciplina.


