
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI(
    title="API Explorer",
    description="Aplicación para aprender a consumir APIs",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoint principal
@app.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a API Explorer",
        "estado": "Funcionando correctamente"
    }


# Endpoint para buscar un Pokemon
@app.get("/pokemon/{nombre}")
async def buscar_pokemon(nombre: str):

    # Direccion de la API externa
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"

    try:
        # Creamos un cliente HTTP
        async with httpx.AsyncClient(timeout=10.0) as cliente:

            # Realizamos la solicitud GET
            respuesta = await cliente.get(url)

            # Si no existe el Pokemon, devolvemos error 404
            if respuesta.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail="Pokemon no encontrado"
                )

            # Comprobamos otros errores HTTP
            respuesta.raise_for_status()

            # Convertimos la respuesta a JSON
            datos = respuesta.json()

            # Devolvemos solamente la informacion necesaria
            return {
                "nombre": datos["name"],
                "altura": datos["height"],
                "peso": datos["weight"],
                "experiencia": datos["base_experience"],
                "imagen": datos["sprites"]["front_default"],
                "tipos": [
                    tipo["type"]["name"]
                    for tipo in datos["types"]
                ],
                "habilidades": [
                    habilidad["ability"]["name"]
                    for habilidad in datos["abilities"]
                ]
            }

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="No fue posible conectar con PokeAPI"
        )

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="La API externa devolvio un error"
        )
