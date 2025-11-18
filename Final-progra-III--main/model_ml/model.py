import joblib
import numpy as np
import os

def cargar_modelo():
    ruta_modelo = os.path.join(os.path.dirname(__file__), "best_model.pkl")
    modelo = joblib.load(ruta_modelo)
    return modelo

def predecir_cultivo(datos_usuario):
    modelo = cargar_modelo()

    valores = np.array([
        datos_usuario["N"],
        datos_usuario["P"],
        datos_usuario["K"],
        datos_usuario["temperature"],
        datos_usuario["humidity"],
        datos_usuario["ph"],
        datos_usuario["rainfall"],
        datos_usuario["soil_moisture"],
        datos_usuario["soil_type"],
        datos_usuario["sunlight_exposure"],
        datos_usuario["wind_speed"],
        datos_usuario["co2_concentration"],
        datos_usuario["organic_matter"],
        datos_usuario["irrigation_frequency"],
        datos_usuario["crop_density"],
        datos_usuario["pest_pressure"],
        datos_usuario["fertilizer_usage"],
        datos_usuario["growth_stage"],
        datos_usuario["urban_area_proximity"],
        datos_usuario["water_source_type"],
        datos_usuario["frost_risk"],
        datos_usuario["water_usage_efficiency"]
    ]).reshape(1, -1)

    prediccion = modelo.predict(valores)

    return prediccion[0]
