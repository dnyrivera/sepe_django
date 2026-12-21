const campo = document.querySelector("#precio");
const boton = document.querySelector("#calcular");
const resultado = document.querySelector("#resultado");

boton.addEventListener("click", function () {
	const precio = parseFloat(campo.value);

	if (isNaN(precio)) {
		resultado.textContent = "Introduce un precio válido.";
	} else {
		const precioFinal = (precio * 1.04).toFixed(2);
		resultado.textContent = `Precio con 4% de IVA: ${precioFinal} €`;
	}
});
