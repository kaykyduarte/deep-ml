def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    n = len(values)
    soma = 0
    for i in values:
        soma += i


    return soma / n
