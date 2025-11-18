def pedir_datos_usuario():
    print("\n=== INGRESAR DATOS PARA LA PREDICCIÓN ===")

    datos = {}

    datos["N"] = float(input("N (Nitrógeno): "))
    datos["P"] = float(input("P (Fósforo): "))
    datos["K"] = float(input("K (Potasio): "))
    datos["temperature"] = float(input("Temperatura (°C): "))
    datos["humidity"] = float(input("Humedad (%): "))
    datos["ph"] = float(input("pH del suelo: "))
    datos["rainfall"] = float(input("Lluvia (mm): "))
    datos["soil_moisture"] = float(input("Humedad del suelo (%): "))
    datos["soil_type"] = float(input("Tipo de suelo (codificado): "))
    datos["sunlight_exposure"] = float(input("Exposición solar (horas): "))
    datos["wind_speed"] = float(input("Velocidad del viento (km/h): "))
    datos["co2_concentration"] = float(input("CO2 (ppm): "))
    datos["organic_matter"] = float(input("Materia orgánica (%): "))
    datos["irrigation_frequency"] = float(input("Frecuencia de riego (veces/semana): "))
    datos["crop_density"] = float(input("Densidad de cultivo: "))
    datos["pest_pressure"] = float(input("Presión de plagas (escala 0-10): "))
    datos["fertilizer_usage"] = float(input("Uso de fertilizante (kg/ha): "))
    datos["growth_stage"] = float(input("Etapa de crecimiento (codificada): "))
    datos["urban_area_proximity"] = float(input("Proximidad a zonas urbanas (km): "))
    datos["water_source_type"] = float(input("Tipo de fuente de agua (codificado): "))
    datos["frost_risk"] = float(input("Riesgo de helada (0-1): "))
    datos["water_usage_efficiency"] = float(input("Eficiencia del uso de agua (%): "))

    print("\n✔ Datos ingresados correctamente.\n")
    return datos
