from modelo import ContadorCaracteres, ContadorPalabras # Importación necesaria para el nuevo manejador

class ContadorControlador:
    def __init__(self, modelo):
        self.modelo = modelo
        self.vista = None
        self._after_id = None # Identificador para cancelar el loop de conteo en vivo

    def set_vista(self, vista):
        self.vista = vista

    # Manejadores de Eventos
    def manejar_conteo(self):
        # 1. Obtener datos de la Vista (input)
        texto = self.vista.obtener_texto_entrada()
        
        # 2. Actualizar el Modelo (datos y lógica)
        self.modelo.actualizar_texto(texto)
        
        # 3. Sincronizar la Vista (output)
        self.vista.actualizar_resultado(self.modelo.obtener_conteo_formateado())

    def manejar_limpiar(self):
        # Limpiar datos en el Modelo
        self.modelo.limpiar()
        # Limpiar entrada y actualizar resultado en la Vista
        self.vista.limpiar_entrada()
        self.vista.actualizar_resultado(self.modelo.obtener_conteo_formateado())

    def manejar_toggle_conteo_vivo(self):
        if self.vista.obtener_estado_conteo_vivo():
            self._loop_conteo_vivo()
        elif self._after_id:
            # Si el switch está apagado y hay un loop corriendo, cancelarlo
            self.vista.after_cancel(self._after_id) 
            self._after_id = None

    def _loop_conteo_vivo(self):
        # Ejecuta manejar_conteo cada 150ms si el modo 'vivo' está activo
        if self.vista.obtener_estado_conteo_vivo():
            self.manejar_conteo()
            self._after_id = self.vista.after(150, self._loop_conteo_vivo)

    def manejar_cambio_modo_conteo(self, modo: str):
        # Decide qué lógica de conteo usar basándose en la selección de la Vista
        if modo == "Caracteres":
            nueva_logica = ContadorCaracteres()
        elif modo == "Palabras":
            nueva_logica = ContadorPalabras()
        else:
            nueva_logica = ContadorCaracteres() 

        # 1. Inyectar la nueva lógica al Modelo (cambio de comportamiento)
        self.modelo.set_logica_contador(nueva_logica)

        # 2. Sincronizar la Vista para mostrar el nuevo conteo
        self.vista.actualizar_resultado(self.modelo.obtener_conteo_formateado())

    def manejar_cambio_tema(self, modo: str):
        # Configuración global del tema de la aplicación (función de la librería ctk)
        self.vista.set_appearance_mode(modo)