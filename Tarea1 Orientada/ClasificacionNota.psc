Algoritmo ClasificacionNota
	Definir nota Como Real
	Escribir 'Ingrese la nota final:'
	Leer nota
	Si nota<0 O nota>10 Entonces
		Escribir 'Resultado: Nota no válida'
	SiNo
		Si nota>=9 Y nota<=10 Entonces
			Escribir 'Resultado: Excelente'
		SiNo
			Si nota>=7 Y nota<9 Entonces
				Escribir 'Resultado: Muy bueno'
			SiNo
				Si nota>=6 Y nota<7 Entonces
					Escribir 'Resultado: Aprobado'
				SiNo
					Escribir 'Resultado: Reprobado'
				FinSi
			FinSi
		FinSi
	FinSi
FinAlgoritmo
