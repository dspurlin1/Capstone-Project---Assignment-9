class TemperatureModel:
    

    def __init__(self):
        self._celsius = 0.0

    def set_celsius(self, value: float):
        self._celsius = value

    def get_celsius(self) -> float:
        return self._celsius

    def celsius_to_fahrenheit(self, celsius: float) -> float:
        
        return (celsius * 9 / 5) + 32

    def validate_input(self, text: str) -> tuple[bool, float]:
        
        try:
            value = float(text.strip())
            return True, value
        except ValueError:
            return False, 0.0
