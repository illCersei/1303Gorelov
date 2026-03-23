import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os


# 1 способ
def calculate_amortization_line(C, T, L):
    C_ost = C
    Am_lst = []
    C_ost_lst = []

    for i in range(T):
        Am = (C - L) / T  # Линейная амортизация
        C_ost -= Am  # Остаточная стоимость
        Am_lst.append(round(Am, 2))
        C_ost_lst.append(round(C_ost, 2))

    print("1 способ (линейный)")
    print(f"Am_lst: {Am_lst}")
    print(f"C_ost_lst: {C_ost_lst}")

    return Am_lst, C_ost_lst


# Реализация 2 способа (ускоренный)
def calculate_amortization_fast(C, T, L, k):
    C_ost = C
    Am_lst = []
    C_ost_lst = []
    Aj = 0  # Накопленная амортизация

    for i in range(T):
        Am = k * (1 / T) * (C - Aj)  # Ускоренная амортизация
        Aj += Am  # Обновление накопленной амортизации
        C_ost -= Am  # Остаточная стоимость
        Am_lst.append(round(Am, 2))
        C_ost_lst.append(round(C_ost, 2))

    print("\n2 способ (ускоренный)")
    print(f"Am_lst_2: {Am_lst}")
    print(f"C_ost_lst_2: {C_ost_lst}")

    return Am_lst, C_ost_lst


# Она нужна для вызова функций calculate_amortization_line и calculate_amortization_fast
def main():
    # Индивидуальная задача №6
    print("\nИндивидуальная задача №6")

    C = 15000  # Исходная стоимость
    T = 6  # Период
    L = 0  # Ликвидационная стоимость
    k = 2  # Коэффициент для ускоренной амортизации

    # Рассчитаем амортизацию для обоих способов
    Am_lst, C_ost_lst = calculate_amortization_line(C, T, L)
    Am_lst_2, C_ost_lst_2 = calculate_amortization_fast(C, T, L, k)

    # Вывод паролей из переменных окружения (примечание: только в учебных целях)
    login = os.environ["GORELOV_LOGIN"]
    password = os.environ["GORELOV_PASSWORD"]

    print(f"login: {login}")
    print(f"password: {password}")

    # Создание таблицы для вывода результатов
    Y = range(1, T + 1)
    table1 = list(zip(Y, C_ost_lst, Am_lst))
    table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))

    df1 = pd.DataFrame(
        table1, columns=["Year", "Residual Value (Linear)", "Amortization (Linear)"]
    )
    df2 = pd.DataFrame(
        table2,
        columns=["Year", "Residual Value (Accelerated)", "Amortization (Accelerated)"],
    )

    # Вывод таблиц
    print("\nLinear Amortization Table:")
    print(df1)
    print("\nAccelerated Amortization Table:")
    print(df2)

    # Визуализация
    plt.figure()
    plt.plot(df1["Year"], df1["Residual Value (Linear)"], label="Linear Method")
    plt.plot(
        df2["Year"], df2["Residual Value (Accelerated)"], label="Accelerated Method"
    )
    plt.title("Residual Value Comparison")
    plt.legend()
    plt.savefig("residual_values_comparison.png")
    plt.close()

    # Круговые диаграммы для амортизации
    # Круговая диаграмма для линейной амортизации
    fig, ax = plt.subplots()
    ax.pie(
        Am_lst,
        labels=Y,
        autopct="%1.1f%%",
        shadow=True,
        explode=(0.1,) * T,
        wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    )
    ax.axis("equal")
    plt.savefig("amortization_linear_pie_chart.png")
    plt.close()

    # Круговая диаграмма для ускоренной амортизации
    fig, ax = plt.subplots()
    ax.pie(
        Am_lst_2,
        labels=Y,
        autopct="%1.1f%%",
        shadow=True,
        explode=(0.1,) * T,
        wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    )
    ax.axis("equal")
    plt.savefig("amortization_accelerated_pie_chart.png")
    plt.close()

    # Гистограммы для амортизации
    plt.figure()
    plt.bar(df1["Year"], df1["Amortization (Linear)"])
    plt.title("Amortization Per Year (Linear Method)")
    plt.savefig("amortization_linear_bar_chart.png")
    plt.close()

    plt.figure()
    plt.bar(df2["Year"], df2["Amortization (Accelerated)"])
    plt.title("Amortization Per Year (Accelerated Method)")
    plt.savefig("amortization_accelerated_bar_chart.png")
    plt.close()


main()
