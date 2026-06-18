# CalculadoraTrade (Futuros Perpetuos)

CalculadoraTrade es una herramienta interactiva de terminal escrita en Python, diseñada específicamente para ayudar a los traders a gestionar su riesgo al operar en **Futuros Perpetuos** (optimizada para BingX).

## 🚀 Características Principales

Esta calculadora se centra en el **Control de Riesgo Exacto**. A diferencia de las calculadoras de margen tradicionales, aquí puedes definir cuánto estás dispuesto a perder y la herramienta calculará el resto por ti.

- **Cálculo de Tamaño de Posición basado en Riesgo:** Ingresa la cantidad de USDT que estás dispuesto a perder.
- **Entradas Precisas:** Ingresa tu Precio de Entrada y tu Precio de Stop Loss exactos.
- **Desglose de Apalancamiento:** Genera una tabla instantánea mostrando cuánto Margen (USDT) de tu bolsillo necesitas asignar según el apalancamiento que elijas (desde 1x hasta 150x).
- **Alertas de Liquidación:** Te advierte en rojo o amarillo si el apalancamiento que intentas usar causará que el spread o el precio de liquidación te saquen del trade antes de llegar a tu Stop Loss.

## 🛠️ Requisitos

- Python 3.x
- Librería `rich` (para la interfaz visual de la terminal).

## ⚙️ Instalación y Uso

1. **Clona este repositorio o descarga el código:**
   ```bash
   git clone https://github.com/TobiasVenturelli/CalculadoraTrade.git
   cd CalculadoraTrade
   ```

2. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecuta la calculadora:**
   ```bash
   python CalculadoraTrade.py
   ```

*(Nota: Si usas Windows, también puedes compilar la aplicación en un ejecutable `.exe` independiente utilizando PyInstaller).*

## 💡 ¿Por qué usarla?

Al operar Futuros Perpetuos, muchos traders calculan mal su tamaño de posición o usan un apalancamiento inadecuado para la distancia de su Stop Loss. Esta herramienta asegura que tu matemática de riesgo sea perfecta antes de abrir una operación.

---
**Desarrollado para la gestión profesional del riesgo.** ¡Buenas operaciones!
