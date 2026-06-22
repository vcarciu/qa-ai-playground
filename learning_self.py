# learning_self.py
# Acest fișier este creat pentru a exersa conceptul de clase și "self" în Python.

class Cursant:
    def __init__(self, nume, punctaj_initial):
        # 'self' reprezintă cursantul specific pe care îl creăm în acest moment.
        # Salvăm numele și punctajul ca atribute în interiorul lui self.
        self.nume = nume
        self.punctaj = punctaj_initial

    def saluta(self):
        # Folosim self pentru a citi numele cursantului specific care apelează funcția.
        print(f"Salut! Numele meu este {self.nume}.")

    def adauga_puncte(self, puncte_noi):
        # Folosim self pentru a modifica punctajul cursantului specific.
        self.punctaj += puncte_noi
        print(f"{self.nume} a primit {puncte_noi} puncte. Punctaj total nou: {self.punctaj}")

    def verifica_promovare(self):
        if self.punctaj >= 20:
            print(f"🎉 {self.nume} a promovat cu scorul de {self.punctaj}!")
        else:
            print(f"📚 {self.nume} mai are de învățat. Scorul actual: {self.punctaj}.")


        # ==========================================
# CUM FOLOSIM ACEASTĂ CLASĂ (Creează obiecte reale):
# ==========================================

# 1. Creăm două obiecte (instanțe) diferite din "proiectul" Cursant.
# Când rulăm linia de mai jos, Python apelează __init__ iar 'self' devine variabila 'victor'.
victor = Cursant(nume="Victor", punctaj_initial=10)

# Când rulăm linia de mai jos, Python apelează __init__ iar 'self' devine variabila 'maria'.
maria = Cursant(nume="Maria", punctaj_initial=25)


# 2. Apelăm metodele pentru fiecare obiect în parte:
victor.saluta()  # Va afișa: Salut! Numele meu este Victor.
maria.saluta()   # Va afișa: Salut! Numele meu este Maria.


# 3. Modificăm datele unui singur obiect:
print("--- Adăugăm puncte ---")
victor.adauga_puncte(5)  # Punctajul lui Victor devine 15.

# Verificăm dacă punctajul Mariei a rămas neschimbat (25):
print(f"Punctajul Mariei a rămas: {maria.punctaj}")

victor.verifica_promovare()
maria.verifica_promovare()
