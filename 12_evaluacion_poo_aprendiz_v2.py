"""
================================================================================
EVALUACIÓN PRÁCTICA DE P.O.O. EN PYTHON - NIVEL INTERMEDIO 🐍🧠
================================================================================
NOMBRE DEL APRENDIZ : ___________________________________________________
NÚMERO DE FICHA     : _______________________  FECHA: ___________________

INSTRUCCIONES GENERALES:
------------------------
1. Esta evaluación consta de 7 SECCIONES para un total de 100 PUNTOS.
2. A diferencia de los talleres guiados, aquí NO encontrarás plantillas hechas
   ni pistas con el código escrito en los comentarios.
3. Lee con atención las reglas del problema en cada sección, analiza qué pilar
   o principio de POO debes aplicar y construye tú mismo las clases, constructores,
   atributos, validaciones, métodos y pruebas.
4. Al final de cada sección debes escribir tus propias pruebas creando objetos
   y ejecutando tanto casos válidos como casos de error.
================================================================================
"""

# Si necesitas importar herramientas de Python (por ejemplo, para contratos
# de clases abstractas), hazlo aquí arriba:




# ##############################################################################
# SECCIÓN 1: CLASES, OBJETOS Y MANEJO DE ESTADO INTERNO (15 Puntos)
# Contexto: Préstamo de Portátiles en la Biblioteca del SENA
# ##############################################################################
print("\n========== SECCIÓN 1: CLASES, OBJETOS Y ESTADO ==========")

"""
PROBLEMA A RESOLVER:
La biblioteca necesita controlar el préstamo de sus computadores portátiles.
Diseña la clase `PortatilPrestamo` teniendo en cuenta estas reglas:

1. Al registrar un portátil nuevo, solo se entrega su `codigo` (ej. "SENA-PC01")
   y su `marca`.
2. Todo portátil recién creado debe iniciar automáticamente:
   - Disponible para préstamo (no prestado).
   - Sin ningún aprendiz asignado.
   - Con un contador histórico de préstamos realizados en cero.
3. Método `prestar(nombre_aprendiz)`:
   - Si el equipo ya está prestado, debe rechazar la operación mostrando un
     mensaje que indique quién lo tiene en ese momento.
   - Si está disponible, debe cambiar su estado a prestado, guardar el nombre
     del aprendiz, aumentar en 1 el contador histórico de préstamos y confirmar.
4. Método `devolver()`:
   - Si el equipo NO estaba prestado, debe informar que el portátil ya estaba
     en biblioteca.
   - Si estaba prestado, debe dejarlo disponible nuevamente, limpiar el nombre
     del aprendiz actual y confirmar la devolución.
5. Método `mostrar_estado()`:
   - Muestra el código, la marca, si está disponible o quién lo tiene, y cuántas
     veces se ha prestado en total.

PRUEBA REQUERIDA:
- Crea al menos 2 portátiles distintos.
- Presta el primero, intenta prestarlo de nuevo a otra persona (debe fallar),
  intenta devolver el segundo que nunca se prestó (debe avisar), devuelve el
  primero, vuélvelo a prestar y muestra el estado final de ambos equipos.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 1 AQUÍ:
class PortatilPrestamo:
    def __init__(self,codigo,marca):
        self.codigo = codigo
        self.marca = marca
        self.__pretamo = True

    def ver_prestamo(self):
        return self.__pretamo

    def mostrar_estado(self):
        if self.__pretamo == True:
            print("La laptop se puede prestar")
        else:
            print("La laptop se encuetran prestada")

    def prestar(self,nombre):
        if self.__pretamo == True:
            print(f"{nombre} se le realuizara el prestamo de la Laptop {self.codigo} de la marca {self.marca}")
            self.__pretamo = False
        else:
            print("Lo sentimos la laptop ya se encuetra en prestamo")

    def devolver(self):
        if self.__pretamo == False:
            print(f"La laptop {self.codigo} de la marca {self.marca} ha sido devuelta")
            self.__pretamo = True
        else:
            print(f"La Laptop {self.codigo} no ha sido prestada")

#============================
#Zona de pruebas
#===========================

if __name__ == "__main__":

    laptop_1 = PortatilPrestamo(codigo="SENA-PC01",marca="LENOVO")
    laptop_2 = PortatilPrestamo(codigo="SENA-PC02",marca="HP")

    laptop_1.prestar(nombre="Carlos Perez")
    laptop_1.prestar(nombre="Andres Lopez")
    laptop_1.mostrar_estado()
    laptop_2.devolver()
    laptop_1.devolver()
    laptop_1.mostrar_estado()
    laptop_2.mostrar_estado()
        



# ##############################################################################
# SECCIÓN 2: ENCAPSULAMIENTO Y REGLAS DE SEGURIDAD (15 Puntos)
# Contexto: Tarjeta Corporativa de Viáticos Empresariales
# ##############################################################################
print("\n=============== SECCIÓN 2: ENCAPSULAMIENTO ===============")

"""
PROBLEMA A RESOLVER:
Una empresa entrega a sus viajeros una tarjeta para gastos de transporte y hotel.
Diseña la clase `TarjetaViaticos` protegiendo su información sensible:

1. Al crearse recibe el nombre del `empleado` (público), una `clave` de seguridad
   y un `cupo_inicial`.
   - Tanto el cupo de dinero como la clave deben quedar ESTRICTAMENTE PRIVADOS
     para que nadie pueda verlos ni modificarlos directamente desde afuera.
   - Si intentan crear la tarjeta con un cupo inicial negativo, el cupo debe
     iniciar en 0.
2. Método `consultar_cupo(clave_ingresada)`:
   - Solo si la clave coincide, muestra y retorna el cupo actual. Si no coincide,
     deniega el acceso y retorna None.
3. Método `recargar_cupo(monto)`:
   - El monto debe ser mayor a cero y, por política antifraude, una sola recarga
     no puede superar $500.000. Si incumple cualquiera de las dos reglas, rechaza
     la operación indicando el motivo.
4. Método `registrar_gasto(concepto, valor, clave_ingresada)`:
   - Antes de descontar el dinero debe verificar tres condiciones: que la clave
     sea correcta, que el valor sea positivo y que alcance el cupo disponible.
   - Si falla alguna, explica la razón exacta sin descontar nada; si pasa todas,
     descuenta el valor y muestra el comprobante del gasto.
5. Método `cambiar_clave(clave_actual, clave_nueva)`:
   - Permite actualizar la clave únicamente si la clave actual es correcta y la
     clave nueva es diferente a la anterior.

PRUEBA REQUERIDA:
- Crea una tarjeta y pon a prueba todos los bloqueos de seguridad (recarga
  negativa, recarga mayor al tope, clave incorrecta, gasto superior al cupo).
- Cambia la clave con éxito y registra un gasto válido usando la nueva clave.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 2 AQUÍ:

class TarjetaViaticos:
    def __init__(self,empleado):
        self.nombre = empleado
        self.__clave = 2210
        self.__cupo_inicial = 0

    def crear_tarjeta(self):
        if self.__cupo_inicial < 0:
            self.__cupo_inicial = 0

    def ver_cupo(self):
        return self.__cupo_inicial

    def consultar_cupo(self,clave):
        if clave == self.__clave:
            print(f"Tu saldo es de ${self.ver_cupo()}")
        else:
            print("Acceso denagado vuelvo a intetar despues")
            return None

    def recargar(self,monto):
        if monto > 500000:
            print("Lo sentimos el monto a depositar no esta permitido por temas legales")
        elif monto < 0:
            print("Lo sentimos el monto debe ser superior a cero")
        else:
            self.__cupo_inicial += monto
            print("La recarga se a relizado con éxito")

    def cambiar_clave(self,clave):
        if clave == self.__clave:
            print("Acceso permitido cambiar clave...")
            self.__clave = input("Ingrese su nueva contraseña: ")
        else:
            print("Acceso denegado vuelvalo a intetar mas tarde")

    def gasto(self,costo):
        if costo > self.__cupo_inicial:
            print(f"Lo sentimos {self.nombre} no se puede realizar la compra. Cupo insuficiente")
        else:
            self.__cupo_inicial -= costo
            print(f"{self.nombre} Su compra se a realizado con éxito")

#==========================+
# Zona de pruebas
#==========================

if __name__ == "__main__":

    tarjeta = TarjetaViaticos(empleado="Andres Benavides")

    tarjeta.recargar(monto=510000)
    tarjeta.recargar(monto=-1233)
    tarjeta.recargar(monto=321000)
    tarjeta.consultar_cupo(clave=2210)
    tarjeta.cambiar_clave(clave=1234)
    tarjeta.gasto(costo=12000)
    tarjeta.gasto(costo=400000)
        



# ##############################################################################
# SECCIÓN 3: HERENCIA, REUTILIZACIÓN Y SOBRESCRITURA (15 Puntos)
# Contexto: Nómina de una Empresa de Desarrollo de Software
# ##############################################################################
print("\n================== SECCIÓN 3: HERENCIA ===================")

"""
PROBLEMA A RESOLVER:
Construye una jerarquía de clases para liquidar el pago mensual del personal
evitando repetir atributos o código común:

1. Clase base `Empleado`:
   - Recibe `nombre`, `documento` y `salario_base`.
   - Método `calcular_pago()`: en un empleado general retorna su salario base.
   - Método `mostrar_colilla()`: imprime el nombre, documento y el total a pagar
     apoyándose en el resultado de `calcular_pago()`.

2. Clase hija `Desarrollador`:
   - Además de los datos base de cualquier empleado, recibe su `lenguaje`
     principal y la cantidad de `horas_extra` realizadas en el mes.
   - Reutiliza el constructor de la clase padre.
   - Adapta `calcular_pago()` para que sume $35.000 por cada hora extra al
     salario base.
   - Adapta `mostrar_colilla()` reutilizando la impresión del padre y agregando
     debajo el lenguaje y las horas extra trabajadas.

3. Clase hija `EjecutivoComercial`:
   - Además de los datos base, recibe `ventas_acumuladas` (puede iniciar en 0).
   - Reutiliza el constructor de la clase padre.
   - Método exclusivo `registrar_venta(monto)`: suma el monto a las ventas
     acumuladas únicamente si es mayor a cero.
   - Adapta `calcular_pago()`: recibe su salario base más el 8% de comisión sobre
     sus ventas acumuladas; adicionalmente, si sus ventas superan $5.000.000,
     gana un bono extra de cumplimiento de $250.000.

PRUEBA REQUERIDA:
- Crea un `Desarrollador` y un `EjecutivoComercial`, regístrale varias ventas al
  comercial para que supere la meta de los 5 millones y muestra la colilla de ambos.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 3 AQUÍ:

class Empleado():
    def __init__(self,nombre,documento,salario_base):
        self.nombre = nombre
        self.documento = documento
        self.base = salario_base

    def calcular_pago(self):
       pass
          

    def mostrar_colilla(self):
        print(f"Colilla: {self.nombre} ({self.documento}) | Total a pagar: {self.base:,.0f}")

class Desarrollador(Empleado):
    def __init__(self, nombre, documento, salario_base,lenguaje,hora_extra):
        super().__init__(nombre, documento, salario_base)
        self.hora_extra = hora_extra
        self.lenguaje = lenguaje

    def calcular_pago(self):
        self.base += (35000 * self.hora_extra)

    def mostrar_colilla(self):
        print(f"📑Colilla: {self.nombre} ({self.documento}) | Total a pagar: {self.base:,.0f}")
        print(f"  ↳ Cargo: {self.lenguaje} | Horas_extra: {self.hora_extra}")
            
class EjecutivoComercial(Empleado):
    def __init__(self, nombre, documento, salario_base):
        super().__init__(nombre, documento, salario_base)
        self.__valor_ventas = 0

    def ver_venta(self):
        return self.__valor_ventas
    
    def calcular_pago(self):  
        self.base += (self.__valor_ventas * 0.8)
        if self.__valor_ventas > 5000000:
          self.base += 250000

    def mostrar_colilla(self):
        print(f"📑Colilla: {self.nombre} ({self.documento}) | Total a pagar: {self.base:,.0f}")

    def registrar_venta(self,monto):
        self.__valor_ventas += monto
        print(f"💼Venta registrada a {self.nombre} por ${monto:,.2f}. Acumulado: {self.ver_venta():,.0f}")
      

#====================
# Zona de pruebas
#====================

if __name__ == "__main__":

    desarrollador = Desarrollador(nombre="Julian Rios",documento="10324455",salario_base=2800000,lenguaje="Desarrollador PYTHON", hora_extra=10)
    ejecutivo = EjecutivoComercial(nombre="Laura Diaz",documento="52889900",salario_base=2800000)

    ejecutivo.registrar_venta(monto=3200000)
    ejecutivo.registrar_venta(monto=2800000)
    desarrollador.calcular_pago()
    desarrollador.mostrar_colilla()
    ejecutivo.calcular_pago()
    ejecutivo.mostrar_colilla()
    

    

# ##############################################################################
# SECCIÓN 4: POLIMORFISMO (15 Puntos)
# Contexto: Cotizador Logístico de Paquetería
# ##############################################################################
print("\n================ SECCIÓN 4: POLIMORFISMO =================")

"""
PROBLEMA A RESOLVER:
Una empresa de mensajería maneja tres modalidades de despacho. Todas reciben al
crearse el `destinatario` y el `peso_kg` (y el internacional recibe además el
valor de `arancel_aduana`), y todas deben responder a la misma orden
`calcular_costo()` retornando el valor numérico del envío según su propia fórmula:

- `EnvioUrbano`: cuesta una tarifa base de $8.000 más $1.500 por cada kilo.
- `EnvioNacional`: cuesta una tarifa base de $15.000 más $3.200 por cada kilo.
- `EnvioInternacional`: cuesta una tarifa base de $45.000 más $9.000 por cada
  kilo, más el valor de `arancel_aduana`.

Además, crea una función independiente llamada `procesar_lote_envios(lista_envios)`
que reciba una lista con paquetes mezclados de distintas modalidades:
- Debe recorrer los paquetes, mostrar el destinatario y el costo de cada uno,
  y al final mostrar y retornar el dinero total recaudado por todo el lote.
- REGLA ESTRICTA: Está PROHIBIDO usar condicionales (`if`, `elif`, `type`,
  `isinstance`) dentro de `procesar_lote_envios` para preguntar qué tipo de
  envío es. Aprovecha el polimorfismo.

PRUEBA REQUERIDA:
- Crea una lista con al menos 4 envíos combinando las tres modalidades y pásala
  a `procesar_lote_envios`.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 4 AQUÍ:

class TipoEnvio:
    def __init__(self, peso, destino):
        self.peso = peso
        self.destino = destino

    def calcular_costo(self):
        pass


class EnvioUrbano(TipoEnvio):
    def __init__(self, peso, destino):
        super().__init__(peso, destino)
        self.__urbano = 0
        self.tarifa_1 = 8000

    def calcular_costo(self):
        self.__urbano = self.tarifa_1 + (1500 * self.peso)
        print(f"Destino: {self.destino} | Valor del envio: ${self.__urbano}")

    def ver_envio_1(self):
        return self.__urbano


class EnvioNacional(TipoEnvio):
    def __init__(self, peso, destino):
        super().__init__(peso, destino)
        self.__nacional = 0
        self.tarifa_2 = 15000

    def ver_envio_2(self):
        return self.__nacional

    def calcular_costo(self):
        self.__nacional = self.tarifa_2 + (3200 * self.peso)
        print(f"Destino: {self.destino} | Valor del envio: ${self.__nacional}")


class EnvioInternacional(TipoEnvio):
    def __init__(self, peso, destino, arancel_aduana):
        super().__init__(peso, destino)
        self.arancel = arancel_aduana
        self.__internacional = 0
        self.tarifa_3 = 45000

    def ver_envio_3(self):
        return self.__internacional

    def calcular_costo(self):
        self.__internacional = self.tarifa_3 + self.arancel + (9000 * self.peso)
        print(f"Destino: {self.destino} | Valor del envio: ${self.__internacional}")


def clase_envio(tipo_envio):
    tipo_envio.calcular_costo()

# ===================
# Zona de pruebas
# ===================

if __name__ == "__main__":

    envio_1 = EnvioUrbano(destino="Tienda don pepe (Mosquera)",peso=12)
    envio_2 = EnvioInternacional(destino="Tech Corp (Miami)",peso=32,arancel_aduana=1000)
    envio_3 = EnvioUrbano(destino="Ferreteria Central (Madrid)",peso=12)
    envio_4 = EnvioNacional(destino="Drogueria la rebaja (Medellin)",peso=11)

    clase_envio(envio_1)
    clase_envio(envio_2)
    clase_envio(envio_3)
    clase_envio(envio_4)

    total = (envio_1.ver_envio_1()+ envio_2.ver_envio_3()+ envio_3.ver_envio_1()+ envio_4.ver_envio_2())

    print(f"Total del lote: ${total:,}")

    

    

        
        
    




# ##############################################################################
# SECCIÓN 5: ABSTRACCIÓN Y CONTRATOS OBLIGATORIOS (15 Puntos)
# Contexto: Ecosistema de Casa Inteligente (Domótica)
# ##############################################################################
print("\n================ SECCIÓN 5: ABSTRACCIÓN ==================")

"""
PROBLEMA A RESOLVER:
Eres el arquitecto de software de una marca de domótica y debes impedir que
alguien cree un dispositivo genérico o que un programador olvide implementar
las funciones esenciales de energía.

1. Diseña `DispositivoSmart` como una CLASE ABSTRACTA:
   - Recibe la `ubicacion` donde está instalado (ej. "Sala", "Alcoba").
   - Define DOS métodos obligatorios por contrato para todas sus clases hijas:
     * `encender()`: ejecuta la acción particular de encendido del aparato.
     * `calcular_consumo_watts()`: debe retornar un número con el consumo en vatios.
   - Define también un método concreto (ya programado en esta misma clase padre)
     llamado `mostrar_diagnostico()` que imprima la ubicación del aparato y su
     consumo en vatios apoyándose en `calcular_consumo_watts()`.

2. Crea dos clases hijas concretas que cumplan todo el contrato:
   - `BombilloSmart`: recibe `ubicacion` y `color_luz`. Al encender indica que
     ilumina en ese color, y su consumo fijo es de 12 vatios.
   - `AireAcondicionadoSmart`: recibe `ubicacion` y `temperatura`. Al encender
     indica a cuántos grados está enfriando. Si la temperatura configurada es
     menor a 20 grados consume 1200 vatios; si es de 20 grados o más consume
     800 vatios (modo ahorro).

PRUEBA REQUERIDA:
- Demuestra con un bloque `try / except` que Python impide instanciar
  directamente `DispositivoSmart`.
- Crea un bombillo y dos aires acondicionados (uno en 17°C y otro en 22°C),
  enciéndelos y ejecuta `mostrar_diagnostico()` en cada uno.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 5 AQUÍ:
from abc import ABC, abstractmethod
class DispositivoSmart(ABC):
    def __init__(self,ubicacion):
        self.ubicacion = ubicacion

    @abstractmethod
    def encender(self):
        pass
    
    @abstractmethod
    def calcular_consumo_watts(self):
        pass

    def mostrar_diagnostico(self):
        print(f"⚡ Diagnostico [{self.ubicacion}]: Consumo actual de {self.calcular_consumo_watts()}")

class BombilloSmart(DispositivoSmart):
    def __init__(self, ubicacion,color_luz):
        super().__init__(ubicacion)
        self.luz = color_luz

    def encender(self):
        print(f"Bombillo de la {self.ubicacion} encendio con luz color {self.luz}")

    def calcular_consumo_watts(self):
      return 12

class AireAcondicionadoSmart(DispositivoSmart):
    def __init__(self, ubicacion,temperatura):
        super().__init__(ubicacion)
        self.temperatura = temperatura

    def encender(self):
        print(f"Aire acondicionado en {self.ubicacion} enfriando a {self.temperatura}°C")

    def calcular_consumo_watts(self):
        if self.temperatura < 20:
            return 1200
        else:
            return 800
        
#======================
# Zona de prueba
#======================

if __name__ == "__main__":
  try:
    bombillo_1 = DispositivoSmart("Sala")
  except TypeError:
    print("Error: No se puede crear directamente una clase abstracta")

  bombillo_1 = BombilloSmart(ubicacion="Sala Principal", color_luz="Blanco calido")
  aire_1 = AireAcondicionadoSmart(ubicacion="estudio",temperatura=17)
  aire_2 = AireAcondicionadoSmart(ubicacion="Alcoba Principal", temperatura= 22)

bombillo_1.encender()
bombillo_1.mostrar_diagnostico()
aire_1.encender()
aire_1.calcular_consumo_watts()
aire_1.mostrar_diagnostico()
aire_2.encender()
aire_2.calcular_consumo_watts()
aire_2.mostrar_diagnostico()
    
        


# ##############################################################################
# SECCIÓN 6: ALTA COHESIÓN Y BAJO ACOPLAMIENTO (10 Puntos)
# Contexto: Refactorización de un Sistema Académico Mal Diseñado
# ##############################################################################
print("\n======= SECCIÓN 6: COHESIÓN Y BAJO ACOPLAMIENTO ==========")

"""
OBSERVA EL SIGUIENTE CÓDIGO MAL DISEÑADO (NO LO DESCOMENTES, ES SOLO REFERENCIA):
--------------------------------------------------------------------------------
class ExportadorPDF:
    def generar(self, texto):
        print(f"[PDF] Generando documento oficial: {texto}")

class BoletinToderoAcoplado:
    def __init__(self, aprendiz, notas):
        self.aprendiz = aprendiz
        self.notas = notas
        self.exportador = ExportadorPDF()  # <-- ¡Soldado a PDF por dentro!

    def procesar_todo(self):
        promedio = sum(self.notas) / len(self.notas)
        print(f"Conectando a servidor de correo SMTP para {self.aprendiz}...")
        self.exportador.generar(f"{self.aprendiz} sacó {promedio}")
--------------------------------------------------------------------------------

PROBLEMA A RESOLVER:
Rediseña la solución anterior aplicando ALTA COHESIÓN ("cada clase en su único
oficio") y BAJO ACOPLAMIENTO ("piezas intercambiables"):

1. Crea `BoletinNotas` enfocada únicamente en los datos académicos: recibe el
   nombre del `aprendiz` y su lista de `notas`, calcula el promedio con un
   método `calcular_promedio()` y determina si `"APROBÓ"` (promedio >= 3.5) o
   `"REPROBÓ"` con un método `obtener_concepto()`.
2. Crea al menos dos clases exportadoras independientes (por ejemplo,
   `ExportadorPDF` y `ExportadorExcel`) que respondan al mismo método
   `exportar(aprendiz, promedio, concepto)`.
3. Crea `ServicioReportes` que reciba el exportador desde afuera (sin amarrarse
   a uno fijo) y tenga un método `emitir_boletin(boletin)` que tome un objeto
   `BoletinNotas` y delegue la salida al exportador conectado en ese momento.

PRUEBA REQUERIDA:
- Crea el boletín de un aprendiz, emítelo primero usando PDF y luego intercambia
  el exportador a Excel en caliente (sin crear otro boletín ni tocar el código
  de `ServicioReportes`) y vuélvelo a emitir.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 6 AQUÍ:

class BoletinNotas:
    def __init__(self, aprendiz, notas):
        self.aprendiz = aprendiz
        self.notas = notas

    def calcular_promedio(self):
        return sum(self.notas) / len(self.notas)

    def obtener_concepto(self):
        if self.calcular_promedio() >= 3.5:
            return "APROBÓ"
        else:
            return "REPROBÓ"

class ExportadorPDF:
    
    def exportar(self, aprendiz, promedio, concepto):
        print(f"[PDF Oficial] Aprendiz: {aprendiz} | Promedio: {promedio:.1f} | Resultado: {concepto}")


class ExportadorExcel:
    
    def exportar(self, aprendiz, promedio, concepto):
        print(f"[hoja Excel .xlsx] Fila  {aprendiz}  {promedio:.1f} : {concepto}")


class ServicioReportes:
    def __init__(self, exportador):
        self.exportador = exportador

    def emitir_boletin(self, boletin):
        promedio = boletin.calcular_promedio()
        concepto = boletin.obtener_concepto()

        self.exportador.exportar(boletin.aprendiz,promedio,concepto)

#==================
#Zona de pruebas
#==================
if __name__ == "__main__":

  boletin = BoletinNotas("Camilo Vargas", [4.0, 4.2, 4.1])
  servicio_pdf = ServicioReportes(ExportadorPDF())
  servicio_excel = ServicioReportes(ExportadorExcel())

  servicio_excel.emitir_boletin(boletin)
  servicio_pdf.emitir_boletin(boletin)

    
        
    



# ##############################################################################
# SECCIÓN 7: RETO INTEGRADOR FINAL - LOS 4 PILARES UNIDOS (15 Puntos)
# Contexto: Torneo Nacional de Robótica SENA
# ##############################################################################
print("\n=========== SECCIÓN 7: RETO INTEGRADOR FINAL =============")

"""
PROBLEMA A RESOLVER:
Integra Abstracción, Encapsulamiento, Herencia y Polimorfismo para simular una
competencia de robots autónomos:

1. `RobotCompetencia` (Clase Abstracta y Encapsulada):
   - Recibe el `nombre` del robot y el nombre del `centro_formacion`.
   - Tiene un atributo PRIVADO de batería que inicia siempre en 100.
   - Permite consultar el nivel actual de batería mediante un método público.
   - Tiene un método `recargar_bateria(cantidad)` que suma carga solo si la
     cantidad es positiva, asegurándose de que la batería NUNCA pase de 100.
   - Tiene un método controlado `usar_energia(gasto)`: si la batería actual
     alcanza para cubrir el `gasto`, la descuenta y retorna `True`; si no
     alcanza, avisa que el robot no tiene energía suficiente y retorna `False`.
   - Obliga por contrato a todas sus clases hijas a implementar `competir()`.

2. Clases hijas concretas:
   - `RobotSumo`: además de los datos base, recibe `fuerza_empuje_kg`. Al
     `competir()` intenta consumir 35 de energía; si lo logra, imprime su
     maniobra de combate indicando cuántos kilos de empuje aplicó y cuánta
     batería le queda.
   - `RobotVelocista`: además de los datos base, recibe `velocidad_maxima`. Al
     `competir()` intenta consumir 20 de energía; si lo logra, imprime su
     recorrido en pista a máxima velocidad y su batería restante.

3. Clase `ArenaTorneo`:
   - Administra una lista de robots inscritos (inicia vacía).
   - Método `inscribir_robot(robot)`: agrega un robot al torneo.
   - Método `ejecutar_ronda(numero_ronda)`: anuncia la ronda y ordena a todos
     los robots inscritos `.competir()` de forma polimórfica.

PRUEBA REQUERIDA:
- Crea una `ArenaTorneo`, inscribe al menos un `RobotSumo` y un `RobotVelocista`.
- Ejecuta 3 rondas seguidas (en la tercera el robot de sumo deberá quedarse sin
  energía suficiente para competir), recarga al robot de sumo y ejecuta una
  cuarta ronda final donde vuelva a la acción.
"""

# 👇 ESCRIBE TU CÓDIGO DE LA SECCIÓN 7 AQUÍ:

from abc import ABC, abstractmethod

class RobotCompetencia(ABC):
    def __init__(self, nombre, centro_formacion):
        self.nombre = nombre
        self.centro_formacion = centro_formacion
        self.__bateria = 100

    def consultar_bateria(self):
        return self.__bateria

    def recargar_bateria(self, cantidad):
        if cantidad > 0:
            self.__bateria += cantidad
            if self.__bateria > 100:
                self.__bateria = 100
            print(self.nombre, "recargo su bateria.")
            print("Bateria actual:", self.__bateria)
        else:
            print("La cantidad debe ser positiva.")

    def usar_energia(self, gasto):
        if self.__bateria >= gasto:
            self.__bateria -= gasto
            return True
        else:
            print(self.nombre, "no tiene energia suficiente.")
            return False
        
    @abstractmethod
    def competir(self):
        pass

class RobotSumo(RobotCompetencia):
    def __init__(self, nombre, centro_formacion, fuerza_empuje_kg):
        super().__init__(nombre, centro_formacion)
        self.fuerza_empuje_kg = fuerza_empuje_kg

    def competir(self):
        if self.usar_energia(35):
            print(self.nombre, "realiza un golpe.")
            print("Fuerza de empuje:", self.fuerza_empuje_kg, "kg")
            print("Bateria restante:", self.consultar_bateria())

class RobotVelocista(RobotCompetencia):
    def __init__(self, nombre, centro_formacion, velocidad_maxima):
        super().__init__(nombre, centro_formacion)
        self.velocidad_maxima = velocidad_maxima

    def competir(self):
        if self.usar_energia(20):
            print(self.nombre, "recorre la pista a maxima velocidad.")
            print("Velocidad maxima:", self.velocidad_maxima)
            print("Bateria restante:", self.consultar_bateria())

class ArenaTorneo:
    def __init__(self):
        self.robots = []

    def inscribir_robot(self, robot):
        self.robots.append(robot)
        print(robot.nombre, "fue inscrito al torneo.")

    def ejecutar_ronda(self, numero_ronda):
        print("\n========== RONDA", numero_ronda, "==========")

        for robot in self.robots:
            robot.competir()

#========================
#Zona de pruebas
#=======================

if __name__ == "__main__":

  arena = ArenaTorneo()
  sumo = RobotSumo("Titan", "SENA CBA", 80)
  velocista = RobotVelocista("Flash", "SENA CBA", 50)

  arena.inscribir_robot(sumo)
  arena.inscribir_robot(velocista)

  #trecera rondas
  arena.ejecutar_ronda(1)
  arena.ejecutar_ronda(2)
  arena.ejecutar_ronda(3)

  # Recargar
  sumo.recargar_bateria(40)

  #cuarta ronda
  arena.ejecutar_ronda(4)
