import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# 1. Load dataset bersih (hasil kerja Anissa)
df = pd.read_csv("data/cleaned_data.csv")

features = [
    "headshot_ratio",
    "kd_ratio",
    "accuracy",
    "avg_kill_distance",
    "kills_per_match",
    "win_rate",
]
X = df[features]
y = df["is_cheater"]

# 2. Split data latih (80%) dan uji (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Latih model Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Evaluasi
y_pred = model.predict(X_test)
print(f"Akurasi Model: {accuracy_score(y_test, y_pred):.2%}")
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 5. Simpan model ke folder models/
joblib.dump(model, "models/anticheat_rf.joblib")
print("Model berhasil disimpan ke models/anticheat_rf.joblib")
