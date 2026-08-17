Algoritmo RegistroNumeros
	Definir i, num, positivos, negativos, ceros, suma Como Entero
	positivos <- 0
	negativos <- 0
	ceros <- 0
	suma <- 0
	Para i<-1 Hasta 5 Hacer
		Escribir 'Ingrese el número ', i, ':'
		Leer num
		Si num>0 Entonces
			positivos <- positivos+1
		SiNo
			Si num<0 Entonces
				negativos <- negativos+1
			SiNo
				ceros <- ceros+1
			FinSi
		FinSi
		suma <- suma+num
	FinPara
	Escribir ''
	Escribir 'Positivos: ', positivos
	Escribir 'Negativos: ', negativos
	Escribir 'Ceros: ', ceros
	Escribir 'Suma total: ', suma
FinAlgoritmo
