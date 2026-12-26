"""Lancé par GitHub à chaque retour : vérifie la forme, pose les étiquettes, explique ce qui manque. N'exécute rien du retour."""
import json, os, pathlib, subprocess
from retour import APPS, TYPES, rubriques, type_du, verifier

MARQUE = "<!-- controle-automatique -->"
ev = json.loads(pathlib.Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
issue, depot = ev["issue"], ev["repository"]["full_name"]
n, titre, corps = str(issue["number"]), issue["title"], issue["body"] or ""
actuelles = {e["name"] for e in issue["labels"]}


def gh(*a, entree=None):
    return subprocess.run(["gh", *a], input=entree, capture_output=True, text=True, check=True).stdout


problemes = verifier(titre, corps)
genre, app = type_du(titre), rubriques(corps).get("App", "")
voulues = {f"type: {genre}"} if genre else set()
voulues |= {APPS[app]} if app in APPS else set()
if problemes:
    voulues.add("à corriger")
elif not actuelles & {"accepté", "en cours", "publié", "refusé", "doublon"}:
    voulues.add("à trier")
gerees = {"à trier", "à corriger", *APPS.values(), *(f"type: {t}" for t in TYPES)}
args = [x for e in sorted(voulues - actuelles) for x in ("--add-label", e)] + [x for e in sorted((actuelles & gerees) - voulues) for x in ("--remove-label", e)]
if args:
    gh("issue", "edit", n, "-R", depot, *args)

if problemes:
    message = "Ce retour est à corriger :\n\n- " + "\n- ".join(problemes) + "\n\nModifie-le avec l'accord de ton utilisateur, le contrôle repassera tout seul. Une donnée privée reste visible dans l'historique des modifications : si c'est une clé ou un mot de passe, change-le."
else:
    message = "La forme est bonne. L'équipe va lire ce retour."
ancien = next((c for c in json.loads(gh("api", f"repos/{depot}/issues/{n}/comments?per_page=100"))
               if c["user"]["type"] == "Bot" and MARQUE in c["body"]), None)
donnees = json.dumps({"body": f"{MARQUE}\n{message}"})
if ancien:
    gh("api", "-X", "PATCH", f"repos/{depot}/issues/comments/{ancien['id']}", "--input", "-", entree=donnees)
elif problemes or ev["action"] == "opened":
    gh("api", f"repos/{depot}/issues/{n}/comments", "--input", "-", entree=donnees)
