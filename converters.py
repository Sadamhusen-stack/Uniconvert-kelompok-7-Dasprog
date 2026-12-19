# cSpell:disable 
def idr_to_usd(amount: float, rate: float) -> float:
    if rate <= 0:
        raise ValueError("Kurs harus lebih dari 0.")
    return amount / rate


def usd_to_idr(amount: float, rate: float) -> float:
    if rate <= 0:
        raise ValueError("Kurs harus lebih dari 0.")
    return amount * rate


def kg_to_gram(amount: float) -> float:
    if amount < 0:
        raise ValueError("Berat tidak boleh negatif.")
    return amount * 1000.0


def gram_to_kg(amount: float) -> float:
    if amount < 0:
        raise ValueError("Berat tidak boleh negatif.")
    return amount / 1000.0


def c_to_f(celsius: float) -> float:
    return (celsius * 9 / 5) + 32


def f_to_c(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def get_water_state(celsius: float) -> tuple[str, str]:
    if celsius <= 0:
        return "Air dalam bentuk beku (es)", "state-cold"
    if celsius >= 100:
        return "Air dalam bentuk gas (uap)", "state-hot"
    return "Air dalam bentuk cair", "state-liquid"


def format_id(value: float, decimals: int = 2) -> str:
    formatted = f"{value:,.{decimals}f}"
    return formatted.replace(",", "X").replace(".", ",").replace("X", ".")