class Organismus:
    _id_counter = 1

    def __init__(self, druh, vek, hmotnost, kontinent):
        self.id = Organismus._id_counter
        Organismus._id_counter += 1

        self.druh = druh
        self.vek = vek
        self.hmotnost = hmotnost
        self.kontinent = kontinent

    def zakladni_info(self):
        print(f"[{self.id}] {self.druh} | {self.vek} let | {self.hmotnost} kg | {self.kontinent}")


class Savec(Organismus):
    def cinnost(self):
        print("Savec provádí činnost...")


class Lev(Savec):
    def __init__(self, vek, hmotnost, velikost_hlavy):
        super().__init__("Lev", vek, hmotnost, "Afrika")
        self.velikost_hlavy = velikost_hlavy

    def info(self):
        self.zakladni_info()
        print(f"Velikost hlavy: {self.velikost_hlavy} cm\n")

    def cinnost(self):
        print("Lev řve a loví.")


class Slon(Savec):
    def __init__(self, vek, hmotnost, delka_chobotu):
        super().__init__("Slon", vek, hmotnost, "Afrika/Asie")
        self.delka_chobotu = delka_chobotu

    def info(self):
        self.zakladni_info()
        print(f"Délka chobotu: {self.delka_chobotu} cm\n")

    def cinnost(self):
        print("Slon mává chobotem.")


class Netopyr(Savec):
    def __init__(self, vek, hmotnost, rozpeti_kridel):
        super().__init__("Netopýr", vek, hmotnost, "Evropa")
        self.rozpeti_kridel = rozpeti_kridel

    def info(self):
        self.zakladni_info()
        print(f"Rozpětí křídel: {self.rozpeti_kridel} cm\n")

    def cinnost(self):
        print("Netopýr létá a loví hmyz.")


class Delfin(Savec):
    def __init__(self, vek, hmotnost, inteligence):
        super().__init__("Delfín", vek, hmotnost, "Oceán")
        self.inteligence = inteligence

    def info(self):
        self.zakladni_info()
        print(f"Inteligence: {self.inteligence}/10\n")

    def cinnost(self):
        print("Delfín plave a skáče.")

savci = []
for i in range(50):
    typ = i % 4
    if typ == 0:
        savci.append(Lev(5 + i // 4, 180 + i, 35))
    elif typ == 1:
        savci.append(Slon(10 + i // 4, 500 + i * 2, 150))
    elif typ == 2:
        savci.append(Netopyr(1 + i // 4, 0.3, 40 + i))
    else:
        savci.append(Delfin(3 + i // 4, 120 + i, (i % 10) + 1))

print("\n--- VÝPIS 50 SAVCŮ (10 NA ŘÁDEK) ---\n")
for i in range(0, len(savci), 10):
    print(", ".join(str(s.id) for s in savci[i:i+10]))


print("\n--- POLYMORFNÍ CHOVÁNÍ ---\n")
for s in savci[:8]:
    s.info()
    s.cinnost()


def vytvor_objekt_terminal():
    print("\n--- VYTVOŘ NOVÝ OBJEKT ---")
    druh = input("lev / slon / netopyr / delfin: ").strip().lower()

    vek = int(input("Věk: "))
    hmotnost = float(input("Hmotnost: "))

    if druh == "lev":
        return Lev(vek, hmotnost, int(input("Velikost hlavy: ")))
    if druh == "slon":
        return Slon(vek, hmotnost, int(input("Délka chobotu: ")))
    if druh == "netopyr":
        return Netopyr(vek, hmotnost, int(input("Rozpětí křídel: ")))
    if druh == "delfin":
        return Delfin(vek, hmotnost, int(input("Inteligence (1-10): ")))

    print("Neznámý druh.")
    return None
