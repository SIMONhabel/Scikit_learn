import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# Úloha 1 & 2: Načtení a čištění dat
df = pd.read_csv('dataset.csv')
df = df.dropna().drop_duplicates()

# Úloha 3: Vytvoření klasifikační proměnné
# Vytvoříme sloupec s hodnotami True/False a pomocí .astype(int) je převedeme na 1/0
df['passed'] = (df['final_score'] >= 75).astype(int)

# Úloha 4: Explorace (rozdíly mezi skupinami)
print("Průměrné hodnoty pro ty, co prošli (1) a neprošli (0):")
print(df.groupby('passed')[['study_hours', 'attendance', 'sleep']].mean())

# Úloha 5: Model (logistická regrese)
X = df[['study_hours', 'attendance', 'sleep']]
y = df['passed']

# Běžně se data dělí na train/test, přidáme to pro správnost:
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Úloha 6: Vyhodnocení modelu
accuracy = accuracy_score(y_test, predictions)
print(f"Úspěšnost modelu (Accuracy): {accuracy * 100:.2f} %")
print("Matice záměn (Confusion Matrix):")
print(confusion_matrix(y_test, predictions)) 
# Confusion matrix ukazuje, kde model dělá chyby (Falešně pozitivní vs. Falešně negativní)

# Úloha 7: Pravděpodobnost
probabilities = model.predict_proba(X_test)
print("\nUkázka pravděpodobností pro prvních 5 studentů v testovací sadě:")
print(probabilities[:5]) 
# Výstup [0.2, 0.8] znamená -> 20% šance že neprojde (třída 0), 80% šance že projde (třída 1)

# Úloha 8: Interpretace koeficientů
print("\nKoeficienty modelu (co ovlivňuje úspěch):")
for feature, coef in zip(X.columns, model.coef_[0]):
    print(f"{feature}: {coef:.4f}")

# Úloha 10: Vlastní analýza (Příklad: Jaká je korelace docházky a spánku u těch, co selhali?)
failed_students = df[df['passed'] == 0]
custom_analysis = failed_students[['attendance', 'sleep']].corr()
print("\nVlastní analýza: Korelace spánku a docházky u studentů, kteří neprošli:")
print(custom_analysis)