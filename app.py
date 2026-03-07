from __future__ import annotations

from flask import Flask, render_template, request

app = Flask(__name__)

TRANSMISSIONS = ["Manual", "Automática", "CVT", "Otro"]
FUEL_TYPES = ["Gasolina", "Diesel", "Híbrido", "Eléctrico", "Otro"]


def _to_int(value: str) -> int | None:
    value = (value or "").strip()
    if value == "":
        return None
    try:
        return int(value)
    except ValueError:
        return None


def _to_float(value: str) -> float | None:
    value = (value or "").strip()
    if value == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


@app.get("/")
def home():
    # Página con el formulario (vacío)
    return render_template(
        "form.html",
        transmissions=TRANSMISSIONS,
        fuel_types=FUEL_TYPES,
        data=None,
        errors=None,
    )


@app.post("/")
def submit():
    # Leer inputs
    make = (request.form.get("make") or "").strip()
    model = (request.form.get("model") or "").strip()
    transmission = (request.form.get("transmission") or "").strip()
    fuel_type = (request.form.get("fuel_type") or "").strip()

    year = _to_int(request.form.get("year") or "")
    mileage = _to_int(request.form.get("mileage") or "")
    horsepower = _to_int(request.form.get("horsepower") or "")
    cylinders = _to_int(request.form.get("cylinders") or "")
    engine_size = _to_float(request.form.get("engine_size") or "")
    price = _to_float(request.form.get("price") or "")

    # Validación backend (mínima, pero necesaria)
    errors: list[str] = []

    if not make:
        errors.append("La marca es obligatoria.")
    if not model:
        errors.append("El modelo es obligatorio.")
    if transmission not in TRANSMISSIONS:
        errors.append("Selecciona una transmisión válida.")
    if fuel_type not in FUEL_TYPES:
        errors.append("Selecciona un combustible válido.")

    if year is None or not (1886 <= year <= 2100):
        errors.append("El año debe ser un número entre 1886 y 2100.")
    if mileage is None or mileage < 0:
        errors.append("El kilometraje debe ser un número mayor o igual a 0.")
    if horsepower is None or horsepower < 0:
        errors.append("Los HP deben ser un número mayor o igual a 0.")
    if cylinders is None or cylinders < 0:
        errors.append("Los cilindros deben ser un número mayor o igual a 0.")
    if engine_size is None or engine_size <= 0:
        errors.append("El tamaño del motor debe ser mayor a 0.")
    if price is None or price < 0:
        errors.append("El precio debe ser mayor o igual a 0.")

    data = {
        "make": make,
        "model": model,
        "year": year,
        "mileage": mileage,
        "transmission": transmission,
        "fuel_type": fuel_type,
        "horsepower": horsepower,
        "cylinders": cylinders,
        "engine_size": engine_size,
        "price": price,
    }

    return render_template(
        "form.html",
        transmissions=TRANSMISSIONS,
        fuel_types=FUEL_TYPES,
        data=data,
        errors=errors if errors else None,
    )


if __name__ == "__main__":
    app.run(debug=True)