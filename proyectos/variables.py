# es un comentario de una sola linea
""" este 
es un comentario de varias lines"""

#inicializando variables
nombre="nombre del estudiante"
edad=13
estado=True
nota=5.0

#mostrar el contenido de las variables print()
print(nombre)
print(edad)
print(estado)  
print(nota)

#que tipo de dato contiene cada variable.
print(type(nombre)) 
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a otilizar la funcion input para recoger datos por medio del teclado
nombre=input("¿como te llamas?")
edad=input("¿que edad tienes?")
estado=input("¿en que estado de encuentras?")
nota=input("cual es tu nota?")

#para visualizar que guardamos en las variables anteriores
print("Hola,",nombre,"un gusto conocerte")
print("Tu edad es:",edad)
print("Tu estado es:",estado)
print("Tu nota es:",nota)

