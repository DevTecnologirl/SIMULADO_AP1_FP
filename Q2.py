def palindromo(palavra):
    if len(palavra) <= 1:
        return True
    if palavra[0] == palavra[-1]:
        return palindromo(palavra[1:-1])
    else:
        return False

while True:
    palavra = input()
    if palavra == "":
        break
    if palindromo(palavra):
        print(palavra)