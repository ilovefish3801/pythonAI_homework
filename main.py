import pandas as pd

math = [80, 92, 75, 60, 88]
physics = [70, 65, 90, 85, 78]
english = [95, 100, 85, 90, 87]

mathAvg = sum(math) / len(math)
mathMin = min(math)
mathMax = max(math)

physicsAvg = sum(physics) / len(physics)
physicsMin = min(physics)
physicsMax = max(physics)

englishAvg = sum(english) / len(english)
englishMin = min(english)
englishMax = max(english)


maxAvg = max(mathAvg, physicsAvg, englishAvg)

df = pd.DataFrame({
    "Предмет": ["Математика", "Фізика", "Англійська"],
    "Середнє": [mathAvg, physicsAvg, englishAvg],
    "Мінімальне": [mathMin, physicsMin, englishMin],
    "Максимальне": [mathMax, physicsMax, englishMax],
    "Максимальне середнє всіх предметів": ["", maxAvg, ""]
})

print(df)