def start(engine: str, level: int) -> str:
    # start knows the inside steps of every engine
    if engine == "petrol":
        if level < 1:
            raise ValueError("Tank is empty")
        return f"Petrol engine running, {level} litres left"
    if engine == "electric":
        if level < 5:
            raise ValueError("Battery too low")
        return f"Electric motor ready, {level * 4} km range"
    return "Unknown engine"  # easy for the caller to miss


if __name__ == "__main__":
    print(start("petrol", 30))
    print(start("diesel", 30))
