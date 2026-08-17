Algoritmo CompraConDescuento
	Definir nombre Como Cadena
	Definir cantidad Como Entero
	Definir precioUnitario, subtotal, descuento, totalPagar Como Real
	Escribir 'Nombre del cliente:'
	Leer nombre
	Escribir 'Cantidad de productos:'
	Leer cantidad
	Escribir 'Precio unitario:'
	Leer precioUnitario
	subtotal <- cantidad*precioUnitario
	Si subtotal>=100 Entonces
		descuento <- subtotal*0.15
	SiNo
		Si subtotal>=50 Y subtotal<100 Entonces
			descuento <- subtotal*0.10
		SiNo
			descuento <- 0
		FinSi
	FinSi
	totalPagar <- subtotal-descuento
	Escribir ''
	Escribir 'Nombre del cliente: ', nombre
	Escribir 'Subtotal: $', subtotal
	Escribir 'Descuento aplicado: $', descuento
	Escribir 'Total que debe pagar: $', totalPagar
FinAlgoritmo
