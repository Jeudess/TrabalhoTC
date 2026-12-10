# Interpretador da Linguagem L

Este projeto é um interpretador que permite executar programas escritos na linguagem L, estudada na disciplina de Teoria da Computação.

## 1. Variáveis

A linguagem possui três tipos de variáveis:

- **X1, X2, X3, ..., Xn:** variáveis de entrada.
- **Y:** variável de saída.
- **Z1, Z2, Z3, ..., Zn:** variáveis auxiliares.

As variáveis X e Z devem sempre possuir uma numeração. Por exemplo, `X1`, `X2` e `Z1`. Não é permitido utilizar apenas `X` ou `Z`.

## 2. Instruções suportadas

O interpretador suporta três tipos de instruções:

| Instrução | Descrição |
|---|---|
| `V = V + 1` | Incrementa o valor da variável em 1. |
| `V = V - 1` | Decrementa o valor da variável em 1. |
| `IF V != 0 GOTO [L]` | Salta para o marcador L caso a variável seja diferente de zero. |

A letra V representa qualquer variável válida da linguagem.

## 3. Marcadores (Labels)

Todas as linhas de instrução devem começar com um marcador entre colchetes.

- `[A]`, `[B]`, `[C]`: identificam instruções que podem ser utilizadas como destino de um salto.
- `[-]`: indica que a instrução não possui um marcador associado.

## 4. Estrutura dos arquivos TXT

Os programas devem ser escritos em arquivos `.txt`, seguindo a seguinte estrutura:

- **Primeira linha:** valores das variáveis de entrada, separados por espaços.
- **Demais linhas:** instruções do programa.

A quantidade de valores informados na primeira linha determina a quantidade de variáveis de entrada.

Por exemplo, a primeira linha contendo `1 4 1` representa:

- X1 = 1
- X2 = 4
- X3 = 1

## 5. Como funciona

Ao executar o interpretador:

1. Uma lista dos programas disponíveis é exibida.
2. O usuário seleciona o número do programa que deseja executar.
3. O usuário informa se deseja visualizar as snapshots (estados das variáveis durante a execução).
4. O programa selecionado é executado.

## 6. Exemplo de programa

O exemplo abaixo realiza a soma das variáveis X1 e X2.

```
1 2
[A] IF X1 != 0 GOTO [B]
[-] Z1 = Z1 + 1
[-] IF Z1 != 0 GOTO [C]
[B] X1 = X1 - 1
[-] Y = Y + 1
[-] Z1 = Z1 + 1
[-] IF Z1 != 0 GOTO [A]
[C] IF X2 != 0 GOTO [D]
[-] Z1 = Z1 + 1
[-] IF Z1 != 0 GOTO [E]
[D] X2 = X2 - 1
[-] Y = Y + 1
[-] Z1 = Z1 + 1
[-] IF Z1 != 0 GOTO [C]
```

**Entrada:** X1 = 1 e X2 = 2.

**Resultado esperado:** Y = 3.