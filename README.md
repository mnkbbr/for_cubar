# 🧪 Workshop: Test-Driven Development (TDD) & Forgejo Actions

Willkommen zum Praxis-Workshop! 👋 In diesem Repository lernst du, wie der **🔴 Red – 🟢 Green – 🔵 Refactor**-Zyklus funktioniert und wie automatisierte Tests bei jedem `git push` durch **Forgejo Actions** ausgeführt werden.

---

## 🛠️ 1. Voraussetzungen & Setup

Stelle sicher, dass **Git** und **Python 3** installiert sind. Klone anschließend dieses Repository auf deinen Rechner und richte dir eine virtuelle Umgebung ein:

```bash
# 1. Repository klonen (URL durch deine Forgejo-Repo-URL ersetzen)
git clone https://lws-git.git.onstackit.cloud/kirill.kuznetsov/tdd_actions_workshop.git
cd tdd-workshop

# 2. Virtuelle Python-Umgebung erstellen und aktivieren
python3 -m venv .venv
source .venv/bin/activate        # Unter Windows: .venv\Scripts\activate

# 3. Abhängigkeiten (pytest) installieren
pip install -r requirements.txt

```

---

## 📂 2. Projektübersicht

```text
tdd-workshop/
├── .forgejo/
│   └── workflows/
│       └── test.yml        # ⚙️ Konfiguration der CI/CD-Pipeline (Forgejo Actions)
├── calculator.py           # 🧮 Unser Produktivcode (hier wird gerechnet)
├── test_calculator.py      # 🧪 Unsere Unit-Tests für pytest
├── requirements.txt        # 📦 Benötigte Python-Pakete
└── README.md               # 📖 Diese Anleitung inkl. Cheat-Sheet

```

---

## 🚀 3. Deine Aufgaben

Arbeite die folgenden drei Schritte nacheinander durch. Nach jeder Aufgabe lädst du deinen Stand hoch (`git add`, `git commit`, `git push`) und beobachtest das Ergebnis im Tab **Actions** in Forgejo.

### 🔴 Aufgabe 1: Pipeline aktivieren (Ziel: RED)

Aktuell führt unsere Forgejo Action noch keine echten Tests aus.

1. Öffne die Datei `.forgejo/workflows/test.yml`.
2. Suche nach `TODO (Aufgabe 1)` und ersetze den Platzhalter-Befehl durch `pytest`.
3. Speichere die Datei, committe und pushe deine Änderung:
```bash
git add .forgejo/workflows/test.yml
git commit -m "RED: Pytest in Forgejo Action aktiviert"
git push

```


4. **Erwartetes Ergebnis:** In Forgejo erscheint ein **rotes X (❌ Failed)**. Die Pipeline funktioniert – sie hat erfolgreich erkannt, dass unsere Funktionen noch nicht implementiert sind!

---

### 🟢 Aufgabe 2: Produktivcode schreiben (Ziel: GREEN)

Jetzt sorgen wir dafür, dass die bestehenden Tests durchlaufen.

1. Öffne die Datei `calculator.py`.
2. Suche nach `TODO (Aufgabe 2)` und implementiere die Funktionen `addieren` und `subtrahieren`.
*(💡 Hinweis: Schreibe erst einmal den einfachsten Code, der funktioniert – Schönheit kommt später!)*
3. Teste lokal im Terminal mit `pytest`. Wenn alles grün ist, pushe deinen Stand:
```bash
git add calculator.py
git commit -m "GREEN: Addition und Subtraktion implementiert"
git push

```


4. **Erwartetes Ergebnis:** In Forgejo erscheint ein **grüner Haken (✅ Succeeded)**.

---

### 🛡️ Aufgabe 3: Testabdeckung erweitern

Gute Tests prüfen nicht nur den Normalfall, sondern auch Randwerte und falsche Eingaben.

1. Öffne die Datei `test_calculator.py`.
2. Suche nach den `TODO (Aufgabe 3)`-Kommentaren in `test_addieren()` und `test_subtrahieren()` und ergänze die fehlenden Tests.
3. Führe `pytest` lokal aus und pushe deine Änderungen:
```bash
git add test_calculator.py
git commit -m "TEST: Rand- und Fehlertests ergänzt"
git push

```



---

## 🔵 4. Gemeinsames Finale: Refactoring (BLUE)

Sobald bei allen die Pipeline auf **Grün** steht, schauen wir uns gemeinsam `calculator.py` an, verbessern die Code-Qualität (z. B. durch **Type-Hints** ✨) und prüfen über einen letzten Push, dass unsere Tests uns zuverlässig vor Fehlern beim Umbauen schützen.

---

## 📋 6. Cheat-Sheet: TDD, `pytest` & Git

### 🔄 Der TDD-Zyklus (Red – Green – Refactor)

1. **🔴 RED:** Test schreiben, der das gewünschte Verhalten prüft. Tests ausführen -> schlägt fehl.
2. **🟢 GREEN:** Minimalen Code schreiben, damit der Test besteht. Tests ausführen -> läuft durch.
3. **🔵 REFACTOR (Blue):** Code aufräumen (Type-Hints, Lesbarkeit, Duplikate entfernen). Tests erneut ausführen -> bleibt grün.

### ⚡ Wichtige `pytest`-Befehle

| Befehl | Beschreibung |
| --- | --- |
| `pytest` | Führt alle Tests im Projekt aus |
| `pytest -v` | Ausführliche Ausgabe (zeigt jeden einzelnen Testnamen und Status) |
| `pytest -k "addieren"` | Führt nur Tests aus, deren Name `"addieren"` enthält |
| `pytest -x` | Stoppt sofort beim ersten fehlgeschlagenen Test |

### 🎯 Typische Assertions in `pytest`

```python
# Prüft auf Gleichheit
assert addieren(2, 3) == 5

# Prüft, ob ein bestimmter Fehler (Exception) ausgelöst wird
with pytest.raises(TypeError):
    addieren("text", 5)

with pytest.raises(ZeroDivisionError):
    dividieren(10, 0)

```

### 🌿 Git-Workflow für den Workshop

```bash
# 1. Aktuellen Status prüfen (welche Dateien wurden geändert?)
git status

# 2. Alle geänderten Dateien für den Commit vormerken
git add .

# 3. Änderungen lokal speichern (mit aussagekräftiger Nachricht)
git commit -m "Deine Commit-Nachricht"

# 4. Änderungen in Forgejo hochladen (löst die Action automatisch aus!)
git push

```