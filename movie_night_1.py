from pathlib import Path

here = Path(__file__).parent
night_2 = here / "night_2"
night_2.mkdir(exist_ok=True)

print(f"Ready: {night_2.name}")
