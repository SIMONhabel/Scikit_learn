import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 1. Načtení dat
df = pd.read_csv('dataset.csv')

# 2. Čištění dat (vyhození chybějících hodnot a duplikátů)
df = df.dropna()
df = df.drop_duplicates()

# 3. Příprava vstupů (X) a výstupu (y) - ZDE PŘEDPOVÍDÁME ČÍSLO
X = df[['study_hours', 'attendance', 'sleep']] # Uprav podle svých sloupců
y = df['final_score']

# 4. Rozdělení na trénovací a testovací sadu (abychom model netestovali na tom, co už viděl)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Trénink modelu
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Predikce a vyhodnocení
predictions = model.predict(X_test)
print(f"R2 Skóre (úspěšnost modelu): {r2_score(y_test, predictions)}")

# Interpretace koeficientů
for feature, coef in zip(X.columns, model.coef_):
    print(f"Vliv sloupce {feature}: {coef}")
