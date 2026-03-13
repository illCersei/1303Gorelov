import os

my_secret = os.environ["MYSECRET"]
print(my_secret)

# Контейнер расчета
from sympy import *

K, T, C, L = symbols("K T C L")
# 1 Способ

C_ost = 100000
Am_lst = []
C_ost_lst = []
for i in range(5):
    Am = (C - L) / T
    C_ost -= Am.subs({C: 100000, T: 5, L: 0})
    Am_lst.append(round(Am.subs({C: 100000, T: 5, L: 0}), 2))
    C_ost_lst.append(round(C_ost, 2))
print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)

# 2 Способ

Aj = 0
C_ost = 100000
k = 2
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(5):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 100000, T: 5, k: 2})
    Am_lst_2.append(round(Am.subs({C: 100000, T: 5, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print(Am_lst_2)
print(C_ost_lst_2)

# Контейнер табличного вывода

import pandas as pd

Y = range(1, 6)
table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst2", "Am_lst_2"])
print(tfame)
print(tfame2)

# Контерйнер визиализации

import numpy as np
import matplotlib.pyplot as plt

plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am")
plt.savefig("chart1.png")
plt.plot(tfame2["Y"], tfame2["C_ost_lst2"], label="Am2")
plt.savefig("chart2.png")

vals = Am_lst
labels = [str(x) for x in range(1, 6)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    explode=explode,
    autopct="%1.1f%%",
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
)
ax.axis("equal")
plt.savefig("chart3.png")

vals = Am_lst_2
labels = [str(x) for x in range(1, 6)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    explode=explode,
    autopct="%1.1f%%",
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
)
ax.axis("equal")
plt.savefig("chart4.png")

plt.figure()
import numpy as np

table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
plt.bar(tfame["Y"], tfame["Am_lst"])
plt.savefig("chart5.jpeg")
plt.figure()
plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
plt.savefig("chart6.png")

# Индивидуальное задание №4
from sympy import *

K, T, C, L = symbols("K T C L")

C_initial = 2000000
T_value = 16

C_ost = C_initial
Am_lst = []
C_ost_lst = []

for i in range(T_value):
    Am = (C - L) / T
    Am_year = Am.subs({C: C_initial, T: T_value, L: 0})
    C_ost -= Am_year
    Am_lst.append(round(float(Am_year), 2))
    C_ost_lst.append(round(float(C_ost), 2))

print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)

Aj = 0
C_ost = C_initial
k = 2

Am_lst_2 = []
C_ost_lst_2 = []

for i in range(T_value):
    Am = k * 1 / T * (C - Aj)
    Am_year = Am.subs({C: C_initial, T: T_value, k: 2})
    C_ost -= Am_year
    Am_lst_2.append(round(float(Am_year), 2))
    Aj += Am_year
    C_ost_lst_2.append(round(float(C_ost), 2))

print(Am_lst_2)
print(C_ost_lst_2)

import pandas as pd

Y = range(1, T_value + 1)

table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))

tfame = pd.DataFrame(
    table1, columns=["Year", "Residual_Value_Linear", "Amortization_Linear"]
)
tfame2 = pd.DataFrame(
    table2, columns=["Year", "Residual_Value_Accelerated", "Amortization_Accelerated"]
)

print(tfame)
print(tfame2)

plt.figure()
plt.plot(tfame["Year"], tfame["Residual_Value_Linear"], label="Linear")
plt.plot(tfame2["Year"], tfame2["Residual_Value_Accelerated"], label="Accelerated")
plt.legend()
plt.savefig("chart1.png")
plt.close()

vals = Am_lst
labels = [str(x) for x in range(1, T_value + 1)]
explode = tuple([0.05] * T_value)

fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    explode=explode,
    autopct="%1.1f%%",
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
)
ax.axis("equal")
plt.savefig("chart2.png")
plt.close()

vals = Am_lst_2

fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    explode=explode,
    autopct="%1.1f%%",
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
)
ax.axis("equal")
plt.savefig("chart3.png")
plt.close()

plt.figure()
plt.bar(tfame["Year"], tfame["Amortization_Linear"])
plt.savefig("chart4.png")
plt.close()

plt.figure()
plt.bar(tfame2["Year"], tfame2["Amortization_Accelerated"])
plt.savefig("chart5.png")
plt.close()
