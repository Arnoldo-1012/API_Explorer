
// Obtener los elementos HTML
const pokemonInput = document.getElementById("pokemonInput");
const buscarBtn = document.getElementById("buscarBtn");
const resultado = document.getElementById("resultado");

// Detectar cuando el usuario presiona el botón
buscarBtn.addEventListener("click", buscarPokemon);

// Función para buscar un Pokémon
async function buscarPokemon() {

    // Obtener el nombre escrito por el usuario
    const nombre = pokemonInput.value.trim().toLowerCase();

    // Validar que no esté vacío
    if (nombre === "") {
        resultado.innerHTML = "<p>Escribe el nombre de un Pokémon.</p>";
        return;
    }

    // Mostrar mensaje de carga
    resultado.innerHTML = "<p>Buscando Pokémon...</p>";

    try {

        // Consultar nuestro backend
        const respuesta = await fetch(
            `http://127.0.0.1:8000/pokemon/${nombre}`
        );

        // Convertir la respuesta a JSON
        const datos = await respuesta.json();

        // Comprobar si hubo un error
        if (!respuesta.ok) {
            throw new Error(datos.detail || "No se pudo encontrar el Pokémon");
        }

        // Mostrar los resultados
       
    resultado.innerHTML = `
         <div class="pokemon-card">

         <h2>${datos.nombre}</h2>

         <img
            src="${datos.imagen}"
            alt="${datos.nombre}"
            class="pokemon-image"
         >

         <div class="pokemon-info">
            <p><strong>Altura:</strong> ${datos.altura}</p>
            <p><strong>Peso:</strong> ${datos.peso}</p>
            <p><strong>Experiencia:</strong> ${datos.experiencia}</p>
            <p><strong>Tipos:</strong> ${datos.tipos.join(", ")}</p>
            <p><strong>Habilidades:</strong> ${datos.habilidades.join(", ")}</p>
           </div>

     </div>
    `;


    } catch (error) {

        resultado.innerHTML = `<p>Error: ${error.message}</p>`;

    }
}
