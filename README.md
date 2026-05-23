# 🐾 Tanke - Tu Mascota Virtual en la Terminal

¡Bienvenido a **Tanke**, un juego de simulación de mascota virtual que corre directamente en tu terminal! Escrito en Python, este proyecto te permite cuidar de Tanke gestionando sus niveles de energía y felicidad mediante interacciones simples.

---

## 🚀 Características

*   **Métricas en tiempo real:** Controla la energía y felicidad de Tanke.
*   **Menú interactivo:** Elige entre alimentarlo, jugar o dejarlo descansar.
*   **Arte ASCII:** Visualiza a Tanke en la pantalla cuando revisas su estado de salud.
*   **Condición de fin de juego:** Si la energía de Tanke llega a 0, el juego termina.

---

## 📊 Mecánicas del Juego

Cada decisión que tomas afecta directamente el estado de Tanke:

| Acción | Energía | Felicidad |
| :--- | :---: | :---: |
| **1. Alimentar** | `+20` | `+1` |
| **2. Jugar** | `-15` | `+20` |
| **3. Ver Estado** | _Sin cambios_ | _Sin cambios_ |
| **4. No hacer nada** | `-5` | `-20` |

---

## 🛠️ Requisitos e Instalación

Para jugar con Tanke, solo necesitas tener instalado **Python 3**.

1. Clona este repositorio en tu máquina local:
```bash
   git clone [https://github.com/TU_USUARIO/Tanke.git](https://github.com/TU_USUARIO/Tanke.git)
Navega al directorio del proyecto:

Bash
   cd Tanke
Ejecuta el script del juego:

Bash
   python main.py
