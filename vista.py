import customtkinter as ctk

class ContadorVista(ctk.CTk):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador

        # Configuración inicial de la apariencia de customtkinter
        ctk.set_appearance_mode("system")
        ctk.set_default_color_theme("blue")

        self.title("Contador MVC Mejorado")
        self.geometry("520x420")
        self.resizable(False, False)

        self._crear_widgets()

    def _crear_widgets(self):
        # Etiqueta de instrucción
        ctk.CTkLabel(self, text="Escribe tu texto:", font=("Arial", 16, "bold")).pack(pady=(16, 8))

        # Área de texto de entrada
        self.entrada = ctk.CTkTextbox(self, width=480, height=180, wrap="word")
        self.entrada.pack(pady=6)

        # Etiqueta de resultado
        self.resultado = ctk.CTkLabel(self, text="Conteo: 0", font=("Arial", 14, "bold"))
        self.resultado.pack(pady=10)

        # Contenedor para botones
        fila = ctk.CTkFrame(self)
        fila.pack(pady=6)

        # Botones de acción vinculados al Controlador
        ctk.CTkButton(fila, text="Contar", command=self.controlador.manejar_conteo).grid(row=0, column=0, padx=8)
        ctk.CTkButton(fila, text="Limpiar", fg_color="#cc4b4b", hover_color="#b33f3f",
        command=self.controlador.manejar_limpiar).grid(row=0, column=1, padx=8)

        # Switch para habilitar el conteo continuo
        self.conteo_vivo = ctk.CTkSwitch(self, text="Conteo en vivo", command=self.controlador.manejar_toggle_conteo_vivo)
        self.conteo_vivo.pack(pady=4)
        
        # Selector de Modo de Conteo (Caracteres/Palabras)
        modo_fila = ctk.CTkFrame(self)
        modo_fila.pack(pady=4)
        ctk.CTkLabel(modo_fila, text="Contar por:").grid(row=0, column=0, padx=6)
        
        self.selector_modo = ctk.CTkOptionMenu(modo_fila, values=["Caracteres", "Palabras"], 
        command=self.controlador.manejar_cambio_modo_conteo)
        self.selector_modo.set("Caracteres")
        self.selector_modo.grid(row=0, column=1, padx=6)
        
        # Selector de tema
        tema_fila = ctk.CTkFrame(self)
        tema_fila.pack(pady=(8, 12))
        ctk.CTkLabel(tema_fila, text="Tema:").grid(row=0, column=0, padx=6)
        self.tema = ctk.CTkOptionMenu(tema_fila, values=["system", "light", "dark"], 
        command=self.controlador.manejar_cambio_tema)
        self.tema.set("system")
        self.tema.grid(row=0, column=1, padx=6)

    # Métodos para la comunicación bidireccional con el Controlador
    def obtener_texto_entrada(self) -> str:
        # Obtiene el contenido del widget Textbox
        return self.entrada.get("1.0", "end-1c")

    def actualizar_resultado(self, texto_resultado: str):
        # Actualiza el texto de la etiqueta de resultado
        self.resultado.configure(text=texto_resultado)

    def limpiar_entrada(self):
        # Borra todo el contenido del widget Textbox
        self.entrada.delete("1.0", "end")

    def obtener_estado_conteo_vivo(self) -> bool:
        # Devuelve True/False del estado del Switch
        return self.conteo_vivo.get()