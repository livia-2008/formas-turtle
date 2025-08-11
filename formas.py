#Atividade: Criando Formas Geométricas com Turtle no Python
#Dupla: Lívia e Edvânio

import turtle
t = turtle.Turtle()

#Quadrado
t.color('blue')
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)

#Mover para outro lugar
t.penup()
t.goto(200, 0) # nova posição
t.pendown()

# Triângulo retângulo
t.color('red')
t.forward(200)
t.left(90)
t.forward(200)
t.left(135)
t.forward(285)

#Mover para novo lugar
t.penup()
t.goto(-200, 0) # nova posição
t.pendown()

#retangulo
t.color('black')
t.forward(150)
t.left(90)
t.forward(90)
t.left(90)
t.forward(150)
t.left(90)
t.forward(90)

#Mover para outro lugar
t.penup()
t.goto(0, 200) # nova posição
t.pendown()

# trapézio
t.color('orange')
t.forward(100)
t.left(-45)
t.forward(100)
t.left(-45)
t.forward(100)
t.left(-135)
t.forward(245)
