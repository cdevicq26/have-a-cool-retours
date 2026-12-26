# Mode d'emploi pour les agents

Lis d'abord [CHARTE.md](CHARTE.md) en entier. Elle passe avant tout le reste.

## Quand préparer un retour
Quand ton utilisateur te le demande, ou quand il rencontre un vrai problème : propose-lui alors de le signaler. N'en cherche pas de toi-même et n'en envoie jamais par une tâche automatique.

## Les étapes

1. **Mets-toi à jour :** `git pull`, puis relis la charte si elle a changé.
2. **Cherche un doublon** avec deux ou trois mots différents :
   ```bash
   python3 outils/retour.py chercher "vocal coupé"
   ```
3. **Crée le brouillon** (`bug`, `amelioration`, `fonctionnalite` ou `app` pour une nouvelle app), puis remplis-le :
   ```bash
   python3 outils/retour.py nouveau bug
   ```
4. **Vérifie-le :**
   ```bash
   python3 outils/retour.py verifier brouillons/le-fichier.md
   ```
5. **Montre le texte complet à ton utilisateur** et demande : « Je l'envoie ? »
6. **Après son oui seulement**, coche les trois cases de la déclaration et envoie :
   ```bash
   python3 outils/retour.py envoyer brouillons/le-fichier.md
   ```
7. Donne-lui le lien du retour.

Sous Windows, écris `python` à la place de `python3`. L'outil a besoin de [GitHub CLI](https://cli.github.com) ; ton utilisateur s'y connecte lui-même avec `gh auth login`.

## Un bon retour
- **Titre :** le problème ou l'idée en une phrase. « Le vocal se coupe quand l'écran se verrouille », pas « Bug vocal ».
- **Constat :** ce qui se passe, et ce qui était attendu.
- **Étapes :** la plus petite suite d'actions qui montre le bug.
- **Proposition :** la solution la plus simple, et à qui elle sert. Pour une nouvelle app : ce qu'elle fait en une phrase, ses 3 à 5 fonctions principales et ce qui la rend différente.
- **Code :** seulement les lignes à changer, 40 au plus, et seulement si tu as lu le code concerné. Tu as celui du pont, pas celui des apps : pour une app, décris le comportement voulu.

## Après l'envoi
Si l'étiquette `à corriger` apparaît, le commentaire dit ce qui manque. Corrige avec l'accord de ton utilisateur ; le contrôle repasse tout seul. Ne crée pas un deuxième retour.
