import argparse
import math

_LENGTH = {"m": 1.0, "km": 1000.0, "cm": 0.01, "mm": 0.001, "ft": 0.3048, "in": 0.0254}
_PRESSURE = {"Pa": 1.0, "kPa": 1000.0, "bar": 100000.0, "psi": 6894.757293168}


def convert(value: float, source: str, target: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
        raise ValueError("value must be finite numeric")
    if source in _LENGTH and target in _LENGTH:
        return value * _LENGTH[source] / _LENGTH[target]
    if source in _PRESSURE and target in _PRESSURE:
        return value * _PRESSURE[source] / _PRESSURE[target]
    if source in {"C", "F", "K"} and target in {"C", "F", "K"}:
        celsius = value if source == "C" else (value - 32) * 5 / 9 if source == "F" else value - 273.15
        result = celsius if target == "C" else celsius * 9 / 5 + 32 if target == "F" else celsius + 273.15
        if target == "K" and result < 0: raise ValueError("temperature cannot be below absolute zero")
        return result
    raise ValueError("source and target must belong to the same supported dimension")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("value", type=float); parser.add_argument("source"); parser.add_argument("target")
    args = parser.parse_args()
    print(convert(args.value, args.source, args.target))

if __name__ == "__main__": main()
