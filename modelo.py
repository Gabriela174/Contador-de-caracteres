from abc import ABC, abstractmethod

# Lógica de Conteo (Abstracción y Herencia)
class ContadorBase(ABC):
    @abstractmethod
    def contar(self, texto: str) -> int:
        pass

class ContadorCaracteres(ContadorBase):
    def contar(self, texto: str) -> int:
        return len(texto)

class ContadorPalabras(ContadorBase):
    def contar(self, texto: str) -> int:
        # Usa split() para dividir por espacios y contar elementos
        palabras = texto.split()
        return len(palabras)

# Estado del Modelo (Los datos y su manipulación)
class ContadorModelo:
    def __init__(self, logica_contador: ContadorBase):
        self._logica_contador = logica_contador # Lógica inyectada (caracteres por defecto)
        self.texto = ""
        self.conteo = 0

    def set_logica_contador(self, logica: ContadorBase):
        """Método para cambiar la lógica de conteo dinámicamente e recalcular."""
        self._logica_contador = logica
        # Recalcular el conteo con la nueva lógica y el texto actual
        self.conteo = self._logica_contador.contar(self.texto) 

    def actualizar_texto(self, nuevo_texto: str):
        self.texto = nuevo_texto
        # El conteo se realiza usando la lógica inyectada actualmente
        self.conteo = self._logica_contador.contar(self.texto)

    def limpiar(self):
        self.texto = ""
        self.conteo = 0
        # Recalcular el conteo con el texto vacío
        self.conteo = self._logica_contador.contar(self.texto)

    def obtener_conteo_formateado(self) -> str:
        # Formato de salida para la Vista
        return f"Conteo: {self.conteo}"