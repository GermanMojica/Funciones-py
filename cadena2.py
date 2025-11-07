#contar las vocales de una frase

"""cad= input("Ingrese una frase: ")
vocal=("aeiouAEIOU")

cont=0
for letra in cad:
    if letra in vocal:
        cont += 1
print(cont)"""


"""cad=input("Ingrese una palabra: ")
cadminus=cad.lower()

if cadminus == cadminus[::-1]:
    print("La palabra es palindrome")
else:
    print("La palabra no es palindrome")"""
    
    
frase=input("Ingrese una frase: ")
fraeminus=frase.lower()
vocales= ("aeiou")
for letra in frase:
    if letra in vocales:
        letra = "*"
        cambiada=letra
    else:
        frase_m += cambiada
print(frase_m)
