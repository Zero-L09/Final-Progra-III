from UI.ui import pedir_datos_usuario
from model_ml.model import predecir_cultivo

def main():
    print("\n=== SISTEMA DE PREDICCIÓN DE CULTIVOS ===")

    datos = pedir_datos_usuario()

    resultado = predecir_cultivo(datos)

    print(f"\nEl cultivo recomendado es: **{resultado}**\n")

if __name__ == "__main__":
    main()