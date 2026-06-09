# =======================================
# 🎌 Aventura en JAPÓN🎌 
# Prueba que se que es pyton es algo ñañañañañaña
# Creado en este año 2026 en mayonesa
# =======================================

import random
import time

# =============================
# FUNCIONES
#==============================

def escribir (texto):
  for letra in texto:
   print (letra, end="", flush=True)
   time.sleep (0.05)
  print()
  
def separador():
  print("\n" + "=" * 40 + "\n") 
  
  #==============================
  # INTRO
  #==============================
  
separador()
escribir("Bienvenido a la aventura de Japón")
nombre = input("¿Cuál es tu nombre viajero viejo? \n")
separador()
  
# =============================
# Generador de nombres de anime y Gapon
#==============================
adjetivos = ["Shadowin","thunder","Imond","Jowan","ching chon","Wang lang"]
nombres = ["Sakuna","Riyu","Wachin Wanchun","Ji-wong","King Julian","KING BOB","Kowalski"]

nombre_anime = random.choice(adjetivos) + " " + random.choice(nombre)

escribir(f"Tu nombre japones es: {nombre_anime}")

# ==================
# Omikuji (Fortuna)
# =================
fortunas = [
  "Gran suerte esta tarde",
  "Suerte tendras cuando terminas tu tarea",
  "Suerte tienes por que si",
  "No salgas de tu casa"
  ]
  
separador()
input("Presiona enter para tener tu fortuna japones")
  
escribir(random.choice(fortunas))

 #=================================
 #Trivia de Japón
 #=================================
 
separador()
escribir("Trivia de Japón")
 
 
puntos = 0
 
respuesta = input("1.¿Cuál es el capital de Japón?")
if respuesta.lower() == "tokio":
  puntos += 1
  escribir("¡correcto!")
else:
  escribir("incorrecto es tokio")
     
     
     
respuesta = input("2.¿Cuál es el comida que tiene arroz y pez crudo?")
 
if respuesta.lower() == "sushi":
  puntos += 1
  escribir("¡correcto!")
else:
  escribir("incorrecto es suchi")
     
respuesta = input("3.¿Cuál es el juego famoso que se creo en Japón?")
 
if respuesta.lower() == "mario bros":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es mario bros")
 
respuesta = input("4.¿Qué comida de japon muy famoso?")
 
if respuesta.lower() == "Ramen":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Ramen")
 
respuesta = input("5.¿Qué pelicula salio en 1988, es de Fantasía/Aventura y tarda 1h y 27min?")
 
if respuesta.lower() == "Mi vecino Totoro":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Mi vecino Totoro")
     
 
respuesta = input("6.¿Cuales son los colores del bandera de japon?")
 
if respuesta.lower() == "Rojo y Blanco":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Rojo y Blanco")
 
respuesta = input("7.¿Qué serie es de animales y a Michael le gusta?")
 
if respuesta.lower() == "Pokemon":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Pokemon")
 
respuesta = input("8.¿Te gusta japon?")
 
if respuesta.lower() == "Sí":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Sí")
 
respuesta = input("9.¿Teke Teke es un leyenda urbana?")
 
if respuesta.lower() == "Sí":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Sí")
 
respuesta = input("10.¿Cuál es el mejor anime de japon?")
 
if respuesta.lower() == "Naruto":
  puntos += 1
  escribir("¡correcto!")
else:
 'escribir',("incorrecto es Naruto")

separador()
 
escribir(f"tu puntos finales son:{puntos}")
 
  #=======================================
  #Piedra papel o Katana
  #=======================================
  
separador()

escribir("Piedra papel o katana contra alguien japónes")
  
opciones = ("Piedra papel o Katana")
  
cpu_opciones = random.choice(opciones)
  
player_opciones = input("Elige piedra papel o katana: ").lower()
  
print(f"La cpu eligio:" , {cpu_opciones})

if player_opciones == cpu_opciones:
  escribir("¡ES UN EMPATE!")
elif(
    (player_opciones == "piedra" and cpu_opciones == "katana")or
    (player_opciones == "papel" and cpu_opciones == "piedra")or
    (player_opciones == "katana" and cpu_opciones == "papel")
    ):
 escribir("¡GANASTE EZ!")
else:
 escribir ("¡PERDISTE NOOBSITO!")
 
 
 
#=====================================
#Mini tamogochi
#=====================================

separador()
escribir("Tamogochi")

hambre = 5
energia = 5

while True:
  print(
    f'''Hambre: {hambre}
    energia: {energia}
    
    1.Dar comida
    2.Mimir (THE MIMIC)
    3.jugar
    4.salir y nunca volver
    
    '''
    )
    
  opcion = input(">")
    
  if opcion == "1":
     hambre -= 1
     escribir("Tu tamogochi ya comio")
  
  elif opcion == "2":
     energia += 1
     escribir("Tu tamogochi ya esta dormiendo")
  elif opcion == "3":
     energia += 1
     escribir("Tu tamogochi ya jugo")
  elif opcion == "4":
     energia += 1
     escribir("Tu tamogochi ya salio y nunca vuelve")
     break
     
  if hambre <=0:
      hambre = 0
      
  if energia <=0:
      energia = 0
      
#===================================
#hasta luego
#===================================

escribir(f"Gracias por jugar {nombre_anime}!")
escribir(f"Llegaste al final gracias por jugar me tardo como 10000000 de años")
escribir(f"Obtuviste {puntos} en la trivia")

if puntos == 10:
    escribir("ERES UN PRO DE JAPON QUE BUENO!")

elif puntos < 5 and puntos > 0:
    escribir("No eres tan bueno de saber cosas de japon")

else:
    escribir("ERES NOOBSITO QUE MALO")

escribir("Gracias por jugar, hasta luego!")
    
    
    
    
    
    
    
    
    
    
  
 
 
 
 
 
 
 
 



