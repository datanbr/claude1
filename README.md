# LinkedIn Browser Automation

Application Python pour automatiser la navigation sur LinkedIn avec Playwright.

## ⚠️ Avertissement

Cette application est fournie **uniquement à des fins éducatives et de test**. L'automatisation de LinkedIn peut violer leurs conditions d'utilisation. Utilisez cette application de manière responsable et uniquement dans un contexte autorisé.

## 🚀 Fonctionnalités

- ✅ Lancement automatique du navigateur (Chromium, Firefox, ou WebKit)
- ✅ Navigation vers LinkedIn
- ✅ Connexion automatique (optionnelle)
- ✅ Recherche sur LinkedIn
- ✅ Navigation vers le fil d'actualité
- ✅ Récupération des informations du profil
- ✅ Défilement automatique de la page
- ✅ Capture d'écran
- ✅ Mode de navigation manuelle

## 📋 Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

## 🔧 Installation

1. **Cloner le dépôt** (si applicable) ou naviguer vers le répertoire du projet

2. **Installer les dépendances Python:**

```bash
pip install -r requirements.txt
```

3. **Installer les navigateurs Playwright:**

```bash
playwright install
```

4. **Configurer les variables d'environnement:**

Copiez le fichier `.env.example` vers `.env`:

```bash
cp .env.example .env
```

Puis modifiez le fichier `.env` avec vos paramètres:

```env
# LinkedIn Credentials (optionnel)
LINKEDIN_EMAIL=votre_email@example.com
LINKEDIN_PASSWORD=votre_mot_de_passe

# Browser Settings
HEADLESS=false
BROWSER_TYPE=chromium
```

**Options disponibles:**
- `HEADLESS`: `true` pour navigateur invisible, `false` pour visible (recommandé pour débuter)
- `BROWSER_TYPE`: `chromium`, `firefox`, ou `webkit`

## 🎯 Utilisation

### Lancement de l'application

```bash
python main.py
```

### Menu interactif

Une fois lancé, vous verrez un menu avec les options suivantes:

```
1. Se connecter à LinkedIn
2. Effectuer une recherche
3. Naviguer vers le fil d'actualité
4. Récupérer les informations du profil
5. Faire défiler la page
6. Prendre une capture d'écran
7. Navigation manuelle (pause)
0. Quitter
```

### Exemple d'utilisation

1. Lancez l'application: `python main.py`
2. Choisissez l'option `1` pour vous connecter (si identifiants configurés)
3. Choisissez l'option `2` pour effectuer une recherche
4. Choisissez l'option `5` pour faire défiler les résultats
5. Choisissez l'option `6` pour prendre une capture d'écran
6. Choisissez l'option `0` pour quitter

## 📚 Utilisation comme bibliothèque

Vous pouvez également utiliser les modules dans votre propre code:

```python
from browser_launcher import BrowserLauncher
from linkedin_automation import LinkedInAutomation

# Lancement du navigateur
launcher = BrowserLauncher()
page = launcher.start()

# Automatisation LinkedIn
linkedin = LinkedInAutomation(page)
linkedin.navigate_to_linkedin()
linkedin.login()
linkedin.search("python developer")
linkedin.scroll_page(scrolls=5)

# Fermeture
launcher.close()
```

Ou avec le context manager:

```python
from browser_launcher import BrowserLauncher
from linkedin_automation import LinkedInAutomation

with BrowserLauncher() as page:
    linkedin = LinkedInAutomation(page)
    linkedin.navigate_to_linkedin()
    linkedin.login()
    # ... vos actions ...
```

## 📁 Structure du projet

```
.
├── main.py                    # Point d'entrée de l'application
├── browser_launcher.py        # Module de gestion du navigateur
├── linkedin_automation.py     # Module d'automatisation LinkedIn
├── requirements.txt           # Dépendances Python
├── .env.example              # Exemple de configuration
├── .gitignore                # Fichiers à ignorer par Git
└── README.md                 # Ce fichier
```

## 🔒 Sécurité

- **Ne commitez jamais** votre fichier `.env` contenant vos identifiants
- Utilisez des identifiants de test uniquement
- Soyez conscient des limitations de taux de LinkedIn
- Respectez la vie privée des autres utilisateurs

## 🛠️ Développement

### Personnalisation

Vous pouvez étendre les fonctionnalités en modifiant `linkedin_automation.py`:

```python
def ma_fonction_personnalisee(self):
    """Votre fonction d'automatisation personnalisée"""
    # Votre code ici
    pass
```

### Debug

Pour activer le mode debug de Playwright, définissez la variable d'environnement:

```bash
export DEBUG=pw:api
python main.py
```

## ⚙️ Technologies utilisées

- **Python 3.8+**
- **Playwright**: Framework d'automatisation de navigateur moderne
- **python-dotenv**: Gestion des variables d'environnement

## 📝 Licence

Ce projet est fourni "tel quel" sans garantie. Utilisez-le à vos propres risques.

## 🤝 Contribution

Les contributions sont les bienvenues! N'hésitez pas à ouvrir une issue ou une pull request.

## 📧 Support

Pour toute question ou problème, veuillez ouvrir une issue sur le dépôt GitHub.

---

**Note**: Cette application est destinée uniquement à des fins éducatives. Assurez-vous de respecter les conditions d'utilisation de LinkedIn et les lois applicables en matière de protection des données et de confidentialité.
