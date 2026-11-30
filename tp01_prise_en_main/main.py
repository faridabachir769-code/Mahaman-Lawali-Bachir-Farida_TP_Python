# Moyenne pondérée d'un module (20 %, 20 %, 60 %) et décision de validation.
nom_module = "Programmation Python"
note_cc = 14
note_projet = 16
note_examen = 12

moyenne = note_cc * 0.2 + note_projet * 0.2 + note_examen * 0.6

print("Module :", nom_module)
print("Moyenne pondérée :", round(moyenne, 2))
if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")
