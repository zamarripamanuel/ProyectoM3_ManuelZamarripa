
import pandas as pd

# Cargar el archivo original
ventas = pd.read_csv("Notebooks/Avances/Avance 1/ventas.csv")

# Mostrar información general
print("Registros:", len(ventas))
print("Columnas:", len(ventas.columns))

# Mostrar las primeras filas
print(ventas.head())





# Renombrar columnas
ventas = ventas.rename(columns={
    "Cliente_Nombre": "ClienteNombre",
    "edadcliente": "EdadCliente",
    "Direccion_Cliente": "DireccionCliente"
})

# Limpiar MetodoPago
ventas["MetodoPago"] = ventas["MetodoPago"].fillna("No especificado")
ventas["MetodoPago"] = ventas["MetodoPago"].replace("", "No especificado")

# Corregir nombres de ciudades
ventas["CiudadSucursal"] = ventas["CiudadSucursal"].str.title()

ventas["CiudadSucursal"] = ventas["CiudadSucursal"].replace({
    "Bogota": "Bogotá",
    "Medellin": "Medellín",
    "Pereíra": "Pereira"
})

# Recuperar ciudades vacías usando el nombre de la sucursal
ciudades = {
    "bogot": "Bogotá",
    "medell": "Medellín",
    "pereira": "Pereira",
    "cali": "Cali"
}

for palabra, ciudad in ciudades.items():
    ventas.loc[
        ventas["CiudadSucursal"].isna() &
        ventas["SucursalNombre"].str.contains(palabra, case=False, na=False),
        "CiudadSucursal"
    ] = ciudad



# Eliminar registros duplicados por identificador de venta
ventas = ventas.drop_duplicates(
    subset="VentaID",
    keep="first"
).copy()


# Guardar archivo transformado
ventas.to_csv("Notebooks/Avances/Avance 1/ventasTransformed.csv", index=False, encoding="utf-8-sig")

print("Archivo transformado correctamente")
print("Registros finales:", len(ventas))
