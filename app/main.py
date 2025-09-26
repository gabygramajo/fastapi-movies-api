from fastapi import FastAPI, Body, HTTPException, status

movies = [
    {   
        "id": 1,
        "title": "Avatar",
        "overview": "En un exuberante planeta llamado Pandora viven los Na'vi, seres que ... ",
        "year": "2009",
        "rating": 7.8,
        "category": "Acción"
    },
    {
        "id": 2,
        "title": "Inception",
        "overview": "Dom Cobb es un ladrón con la extraña habilidad de robar secretos ...",
        "year": "2010",
        "rating": 8.8,
        "category": "Ciencia Ficción"
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "overview": "Con la ayuda del teniente Jim Gordon y el fiscal de distrito ...",
        "year": "2008",
        "rating": 9.0,
        "category": "Acción"
    },
    {
        "id": 4,
        "title": "Interstellar",
        "overview": "Un equipo de exploradores viaja a través de un agujero de gusano ...",
        "year": "2014",
        "rating": 8.6,
        "category": "Ciencia Ficción"
    },
]

#Instancia de FastAPI
app = FastAPI()

# Nombre de nuestra app
app.title = "API REST con FastAPI"
# Indica la version de nuestra app
app.version = "1.0.0"


@app.get('/movies', tags=['Movies'], status_code=status.HTTP_200_OK)
def get_movies():
    """
    Devuelve la lista completa de películas.
    """
    return movies

@app.get('/movies/{id}', tags=['Movies'], status_code=status.HTTP_200_OK)
def get_movie(id: int):
    """
    Devuelve una película por su ID. Lanza 404 si no se encuentra.
    """
    for movie in movies:
        if movie['id'] == id:
            return movie
    
    raise HTTPException(status_code=404, detail="Película no encontrada")

@app.get('/movies/', tags=['Movies'], status_code=status.HTTP_200_OK)
def get_movie_by_category(category: str):
    """
    Devuelve la primera película que coincide con la categoría indicada.
    Lanza 404 si no se encuentra.
    """
    for movie in movies:
        if movie['category'].lower() == category.lower():
            return movie
    
    raise HTTPException(status_code=404, detail="No hay películas em esa categorías")

@app.post('/movies/', tags=['Movies'], status_code=status.HTTP_201_CREATED)
def create_movie(id: int = Body(),
 title: str  = Body(),
 overview: str  = Body(),
 year: int  = Body(),
 rating: float  = Body(),
 category: str  = Body()
 ):
    """
    Crea una nueva película con los datos enviados en el cuerpo de la petición (JSON).
    """
    new_movie = {
        'id': id,
        'title': title,
        'overview': overview,
        'year': year,
        'rating': rating,
        'category': category
    }
    
    movies.append(new_movie)
    
    return new_movie

@app.put('/movies/{id}', tags=['Movies'], status_code=status.HTTP_200_OK)
def update_movie(
    id: int,
    title: str  = Body(),
    overview: str  = Body(),
    year: int  = Body(),
    rating: float  = Body(),
    category: str  = Body()
):
    """
    Actualiza una película existente. Lanza 404 si no se encuentra.
    """
    for movie in movies:
        if movie['id'] == id:
            movie.update({
                'title': title,
                'overview': overview,
                'year': year,
                'rating': rating,
                'category': category
            })
            return movie
    
    raise HTTPException(status_code=404, detail="Película no encontrada")

@app.delete('/movies/{id}', tags=['Movies'])
def delete_movie(id: int):
    """
    Elimina una película por su ID. Lanza 404 si no se encuentra.
    """
    for movie in movies:
        if movie['id'] == id:
            movies.remove(movie)
            return {"message": "Película eliminada correctamente"}
    
    raise HTTPException(status_code=404, detail="Película no encontrada")