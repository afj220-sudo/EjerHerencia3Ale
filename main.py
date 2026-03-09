#Refernciar a la clase 

from clases.herencia1.taxi import Taxi

def main():
    #Crear el objeto de la clase
    #Pasarle los valores como parametro
    
    coche = Taxi("123-  GTO", "Versa", 1000, "123-a")
    print(coche)
    coche.encender()
    coche.subirPasajeros()
    coche.acelerar()
    coche.frenar()
    coche.cobrarCuotas()
        
if __name__ == '__main__':
    main()
    