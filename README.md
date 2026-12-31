# day-after-day

Publication quotidienne automatique (post + story) sur Instagram pour le compte **`day_after_day_year_after_year`**, lancée via GitHub Actions à **00h00 heure de Montréal** (`America/Toronto`).

## Architecture en bref

- `.github/workflows/publier.yml` : planifie l'exécution quotidienne (`on.schedule`) et permet les tests manuels (`workflow_dispatch`).
- `publish.py` : calcule la date locale (`America/Toronto`), appelle `day_after_day.py`, sauvegarde les fichiers générés sur GitHub, puis publie le post et la story via Meta Graph API (`graph.facebook.com/v21.0`, `IG_USER_ID: 17841441351577620`).
- `day_after_day.py` : génère `{date}_post.jpg`, `{date}_story.jpg` et `{date}_description.txt` (compteur annuel + hashtags ONU).

---

## 1. Changement d'heure (Montréal : EST / EDT)

GitHub Actions évalue `on.schedule` uniquement en **UTC**. Il faut donc ajuster le `cron` dans `.github/workflows/publier.yml` deux fois par an :

| Période à Montréal | Fuseau | Cron UTC dans `publier.yml` |
| :--- | :--- | :--- |
| Hiver (novembre à mars) | EST (`UTC-5`) | `"0 5 * * *"` |
| Été (mars à novembre) | EDT (`UTC-4`) | `"0 4 * * *"` |

### Marche à suivre
1. Ouvre `.github/workflows/publier.yml` sur `main`.
2. Modifie la ligne sous `on.schedule`:
   - Passage à l'heure d'été : `"0 5 * * *"` -> `"0 4 * * *"`
   - Retour à l'heure d'hiver : `"0 4 * * *"` -> `"0 5 * * *"`
3. Commit sur `main`.
4. Vérifie dans l'onglet **Actions** que le prochain run démarre bien à l'heure attendue.

---

## 2. Renouveler ou remplacer le jeton (`IG_TOKEN`)

Le script utilise un jeton Unified Login (`EAAYc...`) stocké dans le secret GitHub `IG_TOKEN`.

### Quand agir
- Erreur `OAuthException` (code `190`) dans les logs de `publier.yml`.
- Expiration approchée du jeton côté Meta.

### Marche à suivre
1. Génère un nouveau jeton valide pour le compte `day_after_day_year_after_year` (format `EAAYc...`, sans espaces).
2. Va dans GitHub : **Settings** -> **Secrets and variables** -> **Actions**.
3. Clique sur **`IG_TOKEN`** -> **Update secret**, colle le jeton, puis enregistre.
4. Lance un test manuel (**Actions** -> **Publier** -> **Run workflow**) avec `publier` **décoché** et `date` vide pour vérifier la connexion (`Compte : day_after_day_year_after_year`).

---

## 3. Préparer l'année suivante (exemple : 2028)

`publish.py` et le calcul des jours bissextiles (`366` jours en 2028) continuent de fonctionner, mais **deux vérifications sont nécessaires** dans `day_after_day.py` :

1. **Hashtags / journées ONU** : la ligne `noms = JOURNEES.get(f"{date:%m-%d}", []) if date.year == 2027 else []` bloque les journées thématiques après 2027.
   - Mets à jour `JOURS` pour l'année suivante (ou retire la condition `if date.year == 2027` si tu veux réutiliser la même table).
   - Garde la limite à 5 hashtags maximum (`noms[:4] + ["DayAfterDay"]`).
2. **Cohérence du calendrier** : vérifie en décembre de l'année en cours que les dates de passage EST/EDT de l'année suivante sont notées.

---

## 4. Surveillance quotidienne & dépannage

### Ce qu'il faut surveiller
- **Onglet Actions** : pastille verte sur `Publier` chaque jour.
- **Fichiers marqueurs** : `{date}_post.ok` et `{date}_story.ok` empêchent les doublons si un run est relancé.
- **Fichiers archivés** : `{date}_post.jpg`, `{date}_story.jpg` et `{date}_description.txt`.

### En cas de publication ratée ou supprimée sur Instagram
1. Supprime sur `main` les fichiers marqueurs concernés (`{date}_post.ok` et/ou `{date}_story.ok`).
2. Si tu veux regénérer les visuels/texte, supprime aussi `{date}_post.jpg`, `{date}_story.jpg` et `{date}_description.txt`.
3. Relance **Actions** -> **Publier** -> **Run workflow** en cochant `publier` et en renseignant `date` (`AAAA-MM-JJ`).

### Test à blanc (sans publier)
1. **Actions** -> **Publier** -> **Run workflow**.
2. Laisse `publier` **décoché** et `date` vide.
3. Vérifie que le job se termine en succès sans pousser de publication sur Instagram.
