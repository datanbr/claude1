"""
LinkedIn Automation Module
Contient les fonctions d'automatisation pour LinkedIn
"""

import os
import time
from playwright.sync_api import Page
from dotenv import load_dotenv


class LinkedInAutomation:
    """Classe pour automatiser les interactions avec LinkedIn"""

    def __init__(self, page: Page):
        load_dotenv()
        self.page = page
        self.email = os.getenv('LINKEDIN_EMAIL')
        self.password = os.getenv('LINKEDIN_PASSWORD')
        self.base_url = "https://www.linkedin.com"

    def navigate_to_linkedin(self):
        """Navigue vers la page d'accueil de LinkedIn"""
        print("📍 Navigation vers LinkedIn...")
        self.page.goto(self.base_url)
        print("✅ Page LinkedIn chargée!")

    def login(self) -> bool:
        """
        Connecte l'utilisateur à LinkedIn

        Returns:
            bool: True si la connexion réussit, False sinon
        """
        if not self.email or not self.password:
            print("⚠️  Identifiants non configurés dans le fichier .env")
            return False

        print("🔐 Tentative de connexion...")

        try:
            # Navigation vers la page de connexion
            self.page.goto(f"{self.base_url}/login")

            # Attendre que le formulaire de connexion soit visible
            self.page.wait_for_selector('input[name="session_key"]', timeout=10000)

            # Remplir le formulaire
            self.page.fill('input[name="session_key"]', self.email)
            self.page.fill('input[name="session_password"]', self.password)

            # Cliquer sur le bouton de connexion
            self.page.click('button[type="submit"]')

            # Attendre la navigation après connexion
            self.page.wait_for_url(f"{self.base_url}/feed/**", timeout=15000)

            print("✅ Connexion réussie!")
            return True

        except Exception as e:
            print(f"❌ Erreur lors de la connexion: {str(e)}")
            return False

    def search(self, query: str):
        """
        Effectue une recherche sur LinkedIn

        Args:
            query: Le terme de recherche
        """
        print(f"🔍 Recherche de: {query}")

        try:
            # Cliquer sur la barre de recherche
            search_box = self.page.wait_for_selector('input[placeholder*="Recherch"]', timeout=10000)
            search_box.fill(query)
            search_box.press('Enter')

            # Attendre que les résultats se chargent
            self.page.wait_for_load_state('networkidle')

            print("✅ Résultats de recherche chargés!")

        except Exception as e:
            print(f"❌ Erreur lors de la recherche: {str(e)}")

    def scroll_page(self, scrolls: int = 3, delay: float = 2.0):
        """
        Fait défiler la page

        Args:
            scrolls: Nombre de défilements
            delay: Délai entre chaque défilement (secondes)
        """
        print(f"📜 Défilement de la page ({scrolls} fois)...")

        for i in range(scrolls):
            self.page.evaluate('window.scrollBy(0, window.innerHeight)')
            print(f"  Défilement {i+1}/{scrolls}")
            time.sleep(delay)

        print("✅ Défilement terminé!")

    def get_profile_info(self) -> dict:
        """
        Récupère les informations du profil actuel

        Returns:
            dict: Dictionnaire contenant les informations du profil
        """
        print("👤 Récupération des informations du profil...")

        try:
            # Naviguer vers le profil
            self.page.goto(f"{self.base_url}/in/me/")
            self.page.wait_for_load_state('networkidle')

            # Extraire les informations (sélecteurs à adapter selon le profil)
            name = self.page.text_content('h1.text-heading-xlarge') or "Non trouvé"
            headline = self.page.text_content('div.text-body-medium') or "Non trouvé"

            info = {
                'name': name.strip(),
                'headline': headline.strip()
            }

            print(f"✅ Profil récupéré: {info['name']}")
            return info

        except Exception as e:
            print(f"❌ Erreur lors de la récupération du profil: {str(e)}")
            return {}

    def navigate_to_feed(self):
        """Navigue vers le fil d'actualité"""
        print("📰 Navigation vers le fil d'actualité...")
        self.page.goto(f"{self.base_url}/feed/")
        self.page.wait_for_load_state('networkidle')
        print("✅ Fil d'actualité chargé!")

    def take_screenshot(self, filename: str = "screenshot.png"):
        """
        Prend une capture d'écran

        Args:
            filename: Nom du fichier de capture
        """
        print(f"📸 Capture d'écran: {filename}")
        self.page.screenshot(path=filename)
        print("✅ Capture enregistrée!")
