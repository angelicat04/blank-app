import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =====================
# Données exemple
# =====================
filieres = [
    {"nom": "Médecine", "RIASEC": {"R": 2, "I": 5, "A": 1, "S": 5, "E": 1, "C": 2}, "Big5": {"O": 3, "C": 5, "E": 2, "A": 4, "N": 1}},
    {"nom": "Ingénierie Informatique", "RIASEC": {"R": 4, "I": 5, "A": 2, "S": 2, "E": 2, "C": 3}, "Big5": {"O": 4, "C": 4, "E": 2, "A": 3, "N": 2}},
    {"nom": "Design Graphique", "RIASEC": {"R": 1, "I": 2, "A": 5, "S": 3, "E": 2, "C": 2}, "Big5": {"O": 5, "C": 3, "E": 3, "A": 4, "N": 2}},
    {"nom": "Psychologie", "RIASEC": {"R": 1, "I": 3, "A": 3, "S": 5, "E": 2, "C": 3}, "Big5": {"O": 4, "C": 3, "E": 3, "A": 5, "N": 3}},
    {"nom": "Gestion et Management", "RIASEC": {"R": 2, "I": 2, "A": 2, "S": 4, "E": 5, "C": 4}, "Big5": {"O": 3, "C": 4, "E": 5, "A": 3, "N": 2}},
]

# =====================
# Interface utilisateur
# =====================
st.title("🧠 Test moteur de recommandation SUCU")

st.markdown("**Entrez vos scores aux différents tests**")

st.subheader("RIASEC (0-5)")
riasec_scores = {}
for dim in ["R", "I", "A", "S", "E", "C"]:
    riasec_scores[dim] = st.slider(dim, 0, 5, 3)

st.subheader("Big Five (0-5)")
big5_scores = {}
for dim, label in zip(["O", "C", "E", "A", "N"], 
                      ["Ouverture", "Conscience", "Extraversion", "Agréabilité", "Neuroticisme"]):
    big5_scores[dim] = st.slider(label, 0, 5, 3)

# =====================
# Algorithme de matching
# =====================
def score_filiere(filiere, riasec_input, big5_input):
    score_riasec = sum(5 - abs(riasec_input[k] - filiere["RIASEC"][k]) for k in riasec_input)
    score_big5 = sum(5 - abs(big5_input[k] - filiere["Big5"][k]) for k in big5_input)
    return score_riasec + score_big5

resultats = []
for f in filieres:
    score = score_filiere(f, riasec_scores, big5_scores)
    resultats.append({"Filière": f["nom"], "Score": score})

df = pd.DataFrame(resultats).sort_values(by="Score", ascending=False)

# =====================
# Affichage résultats
# =====================
st.subheader("📊 Résultats")
st.table(df)

st.subheader("Visualisation")
fig, ax = plt.subplots()
ax.bar(df["Filière"], df["Score"], color="skyblue")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Score de compatibilité")
st.pyplot(fig)
