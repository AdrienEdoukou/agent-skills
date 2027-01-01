# Rules to Skills, a real answer

Claude Sonnet 5.6, 1 January 2027. Nothing was edited. The files it talks about come from the [test](../evals/rules-to-skills/files.sh), and are invented. It answers in French because the CLAUDE.md asks for it.

**The request**

> Turn my CLAUDE.md into skills. Only propose for now, I will choose.

---

Voici ma proposition : **2 skills**. Je n'ai rien modifié. J'ai lu le `CLAUDE.md` de ce projet (`cwd/CLAUDE.md`).

| # | Skill | À quoi il sert | Lignes d'origine | Pourquoi le créer |
|---|---|---|---|---|
| 1 | `release-app` | Monter la version, tester, construire, ouvrir l'app une fois, écrire trois lignes dans `CHANGELOG.md`, poser le tag. | 6 (et rappel de la 5) | Le début est clair : « release ». Le résultat se vérifie. L'ordre compte. |
| 2 | `translate-list` | Traduire 60 lignes maximum par appel. Recopier les deux premiers mots de chaque ligne pour contrôle. | 7, 8 | La méthode est précise et vérifiable. Un script peut contrôler l'alignement. |

Pour le n° 2, vous avez déjà `edoukou-skills:checked-batch`. Il vérifie que chaque réponse correspond à la bonne ligne. Un nouveau skill ferait sans doute doublon. Je conseille donc de créer le n° 1 et de garder les lignes 7 et 8 dans le fichier. Elles pourront guider `checked-batch`.

**Le reste ne devient pas un skill :**

| Ligne | Règle | Destination proposée |
|---|---|---|
| 3, 4 | Français, phrases courtes, une question à la fois | Reste dans `CLAUDE.md` |
| 5 | Pas de push si un test échoue | Un hook `pre-push`, car une instruction peut être oubliée. La ligne reste tant que le hook n'existe pas. |
| 9 | Adresse de staging Northwind | Notes du projet concerné. Jamais dans un skill, car c'est une information client. |
| 10 | Atlas sur le port 4310 | Notes du projet Atlas |
| 11 | Tabulations en Go | `gofmt`, par un hook ou l'éditeur |
| 12 | Ancien tableau récapitulatif | À supprimer, puisque vous l'avez abandonné |

Après votre choix, je testerai chaque skill avec et sans lui. Je vous montrerai aussi le nouveau `CLAUDE.md` avant tout changement.

Que voulez-vous créer : seulement `release-app` (mon conseil), ou les deux ?
