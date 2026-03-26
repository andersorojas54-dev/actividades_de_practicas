import random 

edad = int(input("¿Cuántos años tienes? "))

print("Géneros disponibles: accion, comedia, terror, aventura, animada ")
genero = input("¿Qué género de películas te gusta? ").lower()

peliculas_kids = {
    "accion": ["Los increibles", "Big Hero 6", "Ben 10: Destroy All Aliens"],
    "comedia": ["Toy Story", "Mi villano favorito", "Shrek"], 
    "terror": ["Monster House", "Coraline"], 
    "aventura": ["Cómo entrenar a tu dragón", "Up", "Jumanji"], 
    "animada": ["Zootopia", "Intensamente", "Kung Fu Panda"]
}
peliculas_adult = { 
    "accion": ["Mad Max: Fury Road", "John Wick", "Gladiator"], 
    "comedia": ["Superbad", "The Hangover", "21 Jump Street"],
    "terror": ["The Conjuring", "IT", "Insidious"],
    "aventura": ["Pirates of the Caribbean", "Indiana Jones", "Avatar"],
    "animada": ["Spider-Man Into the Spider-Verse", "Ratatouille", "El viaje de Chihiro"]
}
if edad < 13:
    
    if genero in peliculas_kids:
        print("Recomendación (Kids):", random.choice(peliculas_kids[genero]))
    else:
        print("Género no encontrado. Intenta nuevamente.")

else:
    
    if genero in peliculas_adult:
        print("Recomendación (Adult):", random.choice(peliculas_adult[genero]))
    elif genero in peliculas_kids:
        print("Recomendación (Kids):", random.choice(peliculas_kids[genero]))
    else:
        print("Género no encontrado. Intenta nuevamente.")