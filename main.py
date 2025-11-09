import matplotlib.pyplot as plt
import numpy as np

### Task 1
months = [
    "Січень", "Лютий", "Березень", "Квітень", "Травень", "Червень",
    "Липень", "Серпень", "Вересень", "Жовтень", "Листопад", "Грудень"
]
plan = [120, 135, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240]
fact = [115, 140, 145, 155, 165, 185, 195, 198, 215, 225, 228, 245]


plt.plot(months, plan, label="План")
plt.plot(months, fact, label="Факт")

plt.xlabel("Місяць")
plt.ylabel("Продажі")
plt.title("Продажі за місяцями")

plt.legend()

plt.show()



### Task 2
# ages = np.random.randint(1, 100, size=100)

# plt.hist(ages, bins=10, alpha=0.7, edgecolor="black")
# plt.axvline(ages.mean())

# plt.xlabel("Вік")
# plt.ylabel("Кількість людей")
# plt.title("Розподіл")

# plt.show()



### Task 3
# group1 = np.random.randint(1, 12, size=20)
# group2 = np.random.randint(1, 12, size=20)
# group3 = np.random.randint(1, 12, size=20)

# plt.boxplot([group1, group2, group3], labels=["Group 1", "Group 2", "Group 3"])

# plt.xlabel("Групи")
# plt.ylabel("Бали")
# plt.title("Заголовок")

# plt.show()



### Task 4
# days = ["Понеділок", "Вівторок", "Середа", "Четвер", "П’ятниця", "Субота", "Неділя"]
# temperature = [12.5, 13.0, 11.8, 10.6, 9.9, 8.7, 9.3]
# humidity = [65, 60, 72, 75, 80, 85, 78]


# plt.plot(days, temperature, label="Температура")
# plt.plot(days, humidity, label="Вологість")

# plt.xlabel("Дні")
# plt.ylabel("Значення")
# plt.title("Заголовок")

# plt.legend()
# plt.xticks(rotation=45)

# plt.show()



### Task 5
# hours = np.arange(24)
# load = np.random.randint(1, 100, size=24)

# plt.plot(hours, load)
# plt.fill_between(hours, load)

# plt.xlabel("Години")
# plt.ylabel("Навантаження")
# plt.title("Заголовок")

# plt.grid()

# plt.show()



### Task 6
# time = np.arange(1, 11)
# conversion = np.random.uniform(0.01, 0.1, size=10)
# retention = np.random.uniform(0.2, 0.9, size=10)
# avgCheck = np.random.uniform(50, 500, size=10)
# orders = np.random.randint(10, 1000, size=10)   


# a, b = plt.subplots(2, 2)
# a.suptitle("Загальний заголовок")

# b[0, 0].plot(time, conversion)
# b[0, 0].set_title("Конверсія")

# b[0, 1].plot(time, retention)
# b[0, 1].set_title("Утримання")

# b[1, 0].plot(time, avgCheck)
# b[1, 0].set_title("Середній чек")

# b[1, 1].plot(time, orders)
# b[1, 1].set_title("Кількість замовлень")

# plt.show()