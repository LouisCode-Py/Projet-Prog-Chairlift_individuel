from FenetrePrincipale import FenetrePrincipale
from FenetreAccueil import FenetreAccueil

import customtkinter as ctk

# Définition de classe Application
class Application(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gestionnaire de remonte-pente mécanique")
        self.geometry("1200x700")
        self.show_fenetre_accueil()

    # Méthode pour afficher la fenêtre d'accueil
    def show_fenetre_accueil(self):
        self.fenetre = FenetreAccueil(self, self.show_main)
        self.fenetre.pack(fill="both", expand=True)     

    # Méthode pour afficher la fenêtre principale d'accueil
    def show_main(self):
        self.fenetre.destroy()
        self.fenetre = FenetrePrincipale(self)
        self.fenetre.pack(fill="both",expand=True)

    #Loop du MainApp et choix de l'apparence du ctk
if __name__ == "__main__" :
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("green")
    application = Application()
    application.mainloop()
