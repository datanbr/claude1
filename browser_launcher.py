"""
Browser Launcher Module
Gère le lancement et la configuration du navigateur avec Playwright
"""

import os
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from dotenv import load_dotenv


class BrowserLauncher:
    """Classe pour gérer le lancement et la configuration du navigateur"""

    def __init__(self):
        load_dotenv()
        self.headless = os.getenv('HEADLESS', 'false').lower() == 'true'
        self.browser_type = os.getenv('BROWSER_TYPE', 'chromium')
        self.playwright = None
        self.browser: Browser = None
        self.context: BrowserContext = None
        self.page: Page = None

    def start(self) -> Page:
        """
        Lance le navigateur et retourne une page prête à l'emploi

        Returns:
            Page: Instance de la page Playwright
        """
        print(f"🚀 Lancement du navigateur {self.browser_type}...")

        self.playwright = sync_playwright().start()

        # Sélection du type de navigateur
        if self.browser_type == 'firefox':
            browser_engine = self.playwright.firefox
        elif self.browser_type == 'webkit':
            browser_engine = self.playwright.webkit
        else:
            browser_engine = self.playwright.chromium

        # Lancement du navigateur avec options
        self.browser = browser_engine.launch(
            headless=self.headless,
            args=['--start-maximized'] if not self.headless else []
        )

        # Création d'un contexte avec viewport
        self.context = self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )

        # Création d'une nouvelle page
        self.page = self.context.new_page()

        print("✅ Navigateur lancé avec succès!")
        return self.page

    def close(self):
        """Ferme proprement le navigateur et libère les ressources"""
        print("🔒 Fermeture du navigateur...")

        if self.page:
            self.page.close()

        if self.context:
            self.context.close()

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

        print("✅ Navigateur fermé!")

    def __enter__(self):
        """Support du context manager (with statement)"""
        return self.start()

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Support du context manager (with statement)"""
        self.close()
