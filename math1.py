# import math

# def quadra(a , b ,c ):
#     return  (-b + math.sqrt(b**2 - 4 * a * c ) ) / (2 * a)

# print(quadra(4 , 17 , -1))
# print(quadra(-5.6 , 31.1 , 7))
# print(quadra(8 , -1265.789 , 0))

# def aire_cercle(rayon):
#     return math.pi * rayon ** 2

# print(aire_cercle(3.64/2))

# def aire_prisme( longueur , largeur , hauteur):
#     return 2 * (longueur * largeur + longueur * hauteur + largeur * hauteur)

# print(aire_prisme(4.5 , 7 , 12.75))

# def volume(rayon , hauteur):
#     return (math.pi * rayon**2 * hauteur) / 3

# print(volume(2.176 , 3.5))



# def inverser_chaine(chaine):
#     return chaine[::-1]

# print(inverser_chaine("Bonjour tout le monde"))

# print(f"12 {('Bonjour tout le monde')})")

# chaine = "Allo les amis"

# les = chaine[5:8]
# print(les)

def fib (n  = 1):

    if n <= 1:
        return 1
    
    return fib(n) + fib(n - 1)

print(fib(2))