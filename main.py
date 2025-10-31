"""
LinkedIn Browser Automation - Point d'entrée principal
Application de démonstration pour l'automatisation de navigation sur LinkedIn
"""

import time
from browser_launcher import BrowserLauncher
from linkedin_automation import LinkedInAutomation


def main():
    """Fonction principale de l'application"""

    print("=" * 60)
    print("🌐 LinkedIn Browser Automation")
    print("=" * 60)
    print()

    # Initialisation du lanceur de navigateur
    launcher = BrowserLauncher()

    try:
        # Lancement du navigateur
        page = launcher.start()

        # Initialisation de l'automatisation LinkedIn
        linkedin = LinkedInAutomation(page)

        # Navigation vers LinkedIn
        linkedin.navigate_to_linkedin()
        time.sleep(2)

        # Menu interactif
        print()
        print("=" * 60)
        print("Options disponibles:")
        print("=" * 60)
        print("1. Se connecter à LinkedIn")
        print("2. Effectuer une recherche")
        print("3. Naviguer vers le fil d'actualité")
        print("4. Récupérer les informations du profil")
        print("5. Faire défiler la page")
        print("6. Prendre une capture d'écran")
        print("7. Navigation manuelle (pause)")
        print("0. Quitter")
        print("=" * 60)
        print()

        while True:
            choice = input("Votre choix (0-7): ").strip()

            if choice == "0":
                print("👋 Fermeture de l'application...")
                break

            elif choice == "1":
                linkedin.login()

            elif choice == "2":
                query = input("Terme de recherche: ")
                linkedin.search(query)

            elif choice == "3":
                linkedin.navigate_to_feed()

            elif choice == "4":
                info = linkedin.get_profile_info()
                if info:
                    print(f"\n📋 Informations du profil:")
                    print(f"  Nom: {info.get('name', 'N/A')}")
                    print(f"  Titre: {info.get('headline', 'N/A')}\n")

            elif choice == "5":
                scrolls = input("Nombre de défilements (défaut: 3): ").strip()
                scrolls = int(scrolls) if scrolls.isdigit() else 3
                linkedin.scroll_page(scrolls=scrolls)

            elif choice == "6":
                filename = input("Nom du fichier (défaut: screenshot.png): ").strip()
                filename = filename if filename else "screenshot.png"
                linkedin.take_screenshot(filename)

            elif choice == "7":
                print("⏸️  Pause pour navigation manuelle...")
                print("   Vous pouvez maintenant naviguer manuellement.")
                input("   Appuyez sur Entrée pour continuer...")

            else:
                print("❌ Choix invalide!")

            print()

    except KeyboardInterrupt:
        print("\n\n⚠️  Interruption par l'utilisateur (Ctrl+C)")

    except Exception as e:
        print(f"\n❌ Erreur: {str(e)}")

    finally:
        # Fermeture propre du navigateur
        launcher.close()

    print()
    print("=" * 60)
    print("✅ Application terminée!")
    print("=" * 60)


if __name__ == "__main__":
    main()
