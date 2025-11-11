from modelo import ContadorCaracteres, ContadorModelo
from vista import ContadorVista
from controlador import ContadorControlador

if __name__ == "__main__":
    # 1. Creación de la lógica inicial y el Modelo de datos
    logica = ContadorCaracteres()
    modelo_datos = ContadorModelo(logica_contador=logica)

    # 2. Creación del Controlador e inyección del Modelo
    controlador = ContadorControlador(modelo=modelo_datos)

    # 3. Creación de la Vista e inyección del Controlador
    vista = ContadorVista(controlador=controlador)
    
    # 4. Asignación de la Vista al Controlador (conexión bidireccional final)
    controlador.set_vista(vista)

    # 5. Ejecución del bucle principal de la aplicación GUI
    vista.mainloop()