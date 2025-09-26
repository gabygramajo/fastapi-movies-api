## Configuración del entorno
- **Crear entorn virtual:** `python3.13 -m venv venv`
- **Activar entorno:** `source venv/bin/activate`
- **Instelar FastAPI y uvicorn:** 
    - Mediante: `pip install -r requirements.txt` ó `pip install fastapi uvicorn`
- **Ejecutar nuesta App:** 
    - `cd app/`
    - `uvicorn main:app`
    - **Cambiar puerto y que uvicorn reinicie el servidor automáticamente cada vez que detecta un cambio en tu código:** `uvicorn main:app --port 5000 --reload`
  
## FastAPI

### Ver documentación de la API
- **Para ver la documentación:** localhost:port/docs o localhost:port/redoc

### Método GET

El método **`GET`** se usa para solicitar o recuperar datos de un recurso en un servidor. Es un método seguro e idempotente, lo que significa que no modifica el estado del servidor y puedes llamarlo repetidas veces sin causar cambios.

`@app.get('/movies/', tags=['Movies'])`
1. `@app.get()`: 
  
    El decorador `@app.get()` le dice a FastAPI que la función que está inmediatamente debajo de él debe manejar las peticiones HTTP que utilizan el método GET. Las peticiones GET se usan para recuperar o leer datos del servidor sin causar cambios en él. Por ejemplo, al visitar una página web o solicitar una lista de recursos.

2. `('/movies/')`
    
    Esto define la ruta de la URL para el endpoint. Cuando un cliente envía una petición GET a .../movies/ en la API, FastAPI enruta esa petición a la función asociada a este decorador.

3. `tags=['Movies']`

    Este parámetro es parte de las etiquetas (tags) de OpenAPI, que es el estándar que usa FastAPI para generar la documentación de la API. Asignar una etiqueta ('Movies') a la ruta agrupa tu endpoint con otros que tienen la misma etiqueta.

    ¿Para qué sirve? Sirve para organizar la documentación interactiva de la API (la que se ve en /docs o /redoc). En lugar de tener una lista desordenada de endpoints, FastAPI los agrupa por tema. Por ejemplo, todos los endpoints relacionados con películas (GET, POST, PUT, DELETE) aparecerán juntos bajo el encabezado "Movies", lo que hace la API mucho más fácil de entender y usar.

#### Parámetros de Ruta (Path Parameters)

Los parámetros de ruta son valores dinámicos que se incluyen directamente en la URL de una API para identificar un recurso específico. A diferencia de los parámetros de consulta, que van después del signo de interrogación ?, los parámetros de ruta forman parte de la estructura de la URL.
En FastAPI, defines un parámetro de ruta colocando el nombre del parámetro entre llaves {} en el decorador del endpoint. FastAPI toma el valor de esa parte de la URL y lo pasa como un argumento a la función de tu ruta.

```
@app.get('/movies/{id}', tags=['Movies'], status_code=status.HTTP_200_OK)
def get_movie(id: int):    
    pass
```

#### Parámetros de consulta (query parameters) 

Son valores opcionales que se añaden a la URL de una API después de un signo de interrogación ?. Se usan para filtrar, paginar o clasificar los datos que se solicitan, y su sintaxis es: 

- `?key=value&key2=value2`

En FastAPI, defines un parámetro de consulta simplemente declarando un argumento en la función de tu ruta, sin usar las llaves {} en el decorador. FastAPI detecta automáticamente que el argumento no es un parámetro de ruta y lo trata como un parámetro de consulta.
```
@app.get('/movies/', tags=['Movies'], status_code=status.HTTP_200_OK)
def get_movie_by_category(category: str):
    pass
```

### Método POST

El método **`POST`** se utiliza para crear un nuevo recurso en el servidor. A diferencia de GET, que solo lee datos, una petición POST envía datos en el "cuerpo" de la solicitud para que el servidor los procese y, típicamente, los guarde.

En el decorador `@app.post('/movies/', tags=['Movies'])` indica que esta función (`create_movie`) se ejecutará cuando un cliente envíe una petición POST a la URL /movies/. La etiqueta `tags=['Movies']` es una forma de organizar la documentación de tu API.

El Objeto Body
El objeto `Body` se utiliza para especificar que un parámetro de tu función (id, title, overview, etc.) debe ser extraído del cuerpo de la petición HTTP, no de la ruta ni de los parámetros de consulta.

Al escribir `id: int = Body()`, estás diciéndole a FastAPI que:

Espera un campo llamado id en el JSON que el cliente envíe en el cuerpo de la petición.

Valida que el valor de ese campo sea un entero (int). Si el cliente envía un texto o un número decimal, FastAPI devolverá automáticamente un error de validación.

>En este ejemplo, se está usando `Body()` para cada uno de los campos. Esto es útil para una validación individual y para manejar datos simples, pero en la mayoría de los casos, es una práctica más limpia y recomendable agrupar todos los campos en un modelo de datos. 
>Se recomienda utilizar modelos de datos con **`Pydantic`** para agrupar y validar la estructura de los datos que esperas en el cuerpo de la petición. Es una forma mucho más robusta de trabajar con FastAPI.

### Método PUT
El método **`PUT`** se utiliza para actualizar completamente un recurso existente. Si envías un PUT a una URL, el cuerpo de la petición debe contener la representación completa del recurso, reemplazando la versión anterior en el servidor. Es un método idempotente.
- Decorador: `@app.put()`

### Método PATCH
El método **`PATCH`** se usa para actualizar parcialmente un recurso. Es la opción preferida cuando solo quieres modificar uno o algunos campos de un recurso, sin tener que enviar su representación completa. A diferencia de PUT, PATCH no es idempotente.
- Decorador: `@app.patch()`

### Método DELETE
El método **`DELETE`** se utiliza para eliminar un recurso específico del servidor. Es un método idempotente, ya que eliminar un recurso varias veces no cambia su estado después de la primera eliminación exitosa.
- Decorador: `@app.delete()`

## Librerías Útiles: status y HTTPException
Para manejar las respuestas de la API de forma profesional, se usan dos herramientas clave:

`status`: Proporciona un conjunto de constantes predefinidas para los códigos de estado **HTTP**, como `status.HTTP_200_OK` para una petición exitosa o `status.HTTP_404_NOT_FOUND` para un recurso no encontrado. Usar estas constantes hace tu código más legible que usar números directamente.

`HTTPException`: Es una clase especial que te permite lanzar una excepción con un código de estado **HTTP** y un mensaje de detalle. Cuando se lanza, FastAPI automáticamente genera una respuesta de error con el código de estado apropiado y el cuerpo del mensaje, lo que es útil para manejar errores como "Recurso no encontrado".