import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/HeartDiseaseTrain-Test.csv")

print(df["target"].value_counts())

sns.boxplot(x="target", y="resting_blood_pressure", data=df)
plt.title("Target by Resting Blood Pressure")
plt.show()

median_target_pressure = df.groupby(df["target"])["resting_blood_pressure"].median()
mean_target_pressure = df.groupby(df["target"])["resting_blood_pressure"].mean()

print(f"Median target pressure: {median_target_pressure}")
print(f"Mean target pressure: {mean_target_pressure}")

# Nie obserwujemy istotnej różnicy w poziomie ciśnienia między osobami z chorobą serca a osobami zdrowymi. Rozkłady dla obu grup są bardzo podobne, co sugeruje, że samo ciśnienie krwi nie jest silnym czynnikiem rozróżniającym w tym zbiorze danych.
# Występują pojedyncze przypadki bardzo wysokiego ciśnienia w grupie osób zdrowych, jednak nie wpływa to znacząco na ogólny rozkład.

sns.boxplot(x="target", y="cholestoral", data=df)
plt.title("Target by Cholestoral")
plt.show()

median_target_cholesterol = df.groupby(df["target"])["cholestoral"].median()
mean_target_cholesterol = df.groupby(df["target"])["cholestoral"].mean()

print(f"Median target cholesterol: {median_target_cholesterol}")
print(f"Mean target cholesterol: {mean_target_cholesterol}")

# Mimo że osoby zdrowe mają średnio wyższy poziom cholesterolu (o około 10–15 jednostek), rozkłady tej zmiennej w obu grupach w dużym stopniu się pokrywają. Oznacza to, że cholesterol nie jest silnym czynnikiem rozróżniającym osoby chore i zdrowe w tym zbiorze danych.
# Dodatkowo wynik ten jest częściowo nieintuicyjny, co może wynikać z ograniczeń danych, wpływu leczenia lub obecności innych, niewidocznych w zbiorze czynników

sns.boxplot(x="target", y="Max_heart_rate", data=df)
plt.title("Target by Max_heart_rate")
plt.show()

median_target_max_heart_rate = df.groupby(df["target"])["Max_heart_rate"].median()
mean_target_max_heart_rate = df.groupby(df["target"])["Max_heart_rate"].mean()

print(f"Median target max heart rate: {median_target_max_heart_rate}")
print(f"Mean target max heart rate: {mean_target_max_heart_rate}")

# Maksymalne tętno (Max Heart Rate) wyraźnie różni się między grupami — osoby chore osiągają średnio wyższe wartości niż osoby bez choroby (różnica ok. 20 jednostek). Wskazuje to, że wydolność serca może być istotnym czynnikiem związanym z chorobą.

sns.boxplot(x="target", y="oldpeak", data=df)
plt.title("Target by oldpeak")
plt.show()

median_target_old_peak_rate = df.groupby(df["target"])["oldpeak"].median()
mean_target_old_peak_rate = df.groupby(df["target"])["oldpeak"].mean()

print(f"Median target old peak rate: {median_target_old_peak_rate}")
print(f"Mean target old peak rate: {mean_target_old_peak_rate}")

# Zmienna oldpeak wyraźnie różni się między grupami — osoby bez choroby serca mają znacznie wyższe wartości niż osoby chore (różnica około 1 jednostki). Jest to wynik nieintuicyjny, ponieważ wyższe wartości oldpeak są zazwyczaj kojarzone z większym ryzykiem chorób serca. Może to wskazywać na specyfikę datasetu lub wpływ innych czynników niewidocznych w danych.

print(df["chest_pain_type"].value_counts())

mean_target_chest_pain_type = df.groupby(df["chest_pain_type"])["target"].mean() * 100
print(f"Mean target chest pain typ: {mean_target_chest_pain_type}")

# Typ bólu w klatce piersiowej wyraźnie różnicuje ryzyko choroby serca. Najwyższy odsetek przypadków występuje w grupie „Atypical angina” (~80%) oraz „Non-anginal pain” (~77%), podczas gdy „Typical angina” ma znacznie niższe ryzyko (~25%). Oznacza to, że rodzaj bólu jest istotnym czynnikiem związanym z chorobą serca.
# Wynik jest częściowo nieintuicyjny — klasyczny typ bólu („Typical angina”) nie wiąże się z najwyższym ryzykiem, co może wskazywać na bardziej złożoną naturę objawów chorób serca.

# Podsumowanie
# W przeprowadzonej analizie sprawdzono kilka potencjalnych czynników związanych z chorobą serca, takich jak ciśnienie krwi, poziom cholesterolu, maksymalne tętno, reakcję serca na wysiłek (oldpeak) oraz typ bólu w klatce piersiowej.
# Zmienne takie jak ciśnienie krwi i cholesterol nie wykazały wyraźnych różnic między osobami chorymi i zdrowymi, co sugeruje, że w tym zbiorze danych nie są one silnymi predyktorami choroby.
# Z kolei maksymalne tętno oraz oldpeak wykazały wyraźne różnice — osoby chore osiągały średnio wyższe maksymalne tętno (o ok. 20 jednostek), natomiast osoby zdrowe miały wyższe wartości oldpeak.
# Najsilniejszym czynnikiem okazał się typ bólu w klatce piersiowej — niektóre jego rodzaje (np. atypical angina) wiązały się z bardzo wysokim odsetkiem choroby (~80%), podczas gdy inne (typical angina) wykazywały znacznie niższe ryzyko (~25%).
# Wyniki sugerują, że w tym zbiorze danych większe znaczenie mają zmienne opisujące reakcję organizmu na wysiłek oraz charakter objawów niż klasyczne wskaźniki zdrowotne, takie jak cholesterol czy ciśnienie krwi.