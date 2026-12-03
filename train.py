import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")

# iki basit ek ozellik: sulara olan toplam mesafe ve yukseklik farki
for df in (train, test):
    df["Hydro_Dist"] = (df["Horizontal_Distance_To_Hydrology"] ** 2
                        + df["Vertical_Distance_To_Hydrology"] ** 2) ** 0.5
    df["Elev_minus_VDist"] = df["Elevation"] - df["Vertical_Distance_To_Hydrology"]

features = [c for c in train.columns if c not in ("Id", "Cover_Type")]
X = train[features]
y = train["Cover_Type"]

X_tr, X_val, y_tr, y_val = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
model.fit(X_tr, y_tr)
print("Dogrulama dogrulugu:", round(accuracy_score(y_val, model.predict(X_val)), 4))

model.fit(X, y)
sub = pd.DataFrame({"Id": test["Id"], "Cover_Type": model.predict(test[features])})
sub.to_csv("submission.csv", index=False)
print("submission.csv yazildi,", len(sub), "satir")
