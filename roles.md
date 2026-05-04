# IAM Roles (Zero-Trust Simulation)

## DataScientist
Permissions:
- Lire les données anonymisées (`data/curated`)
- Exécuter les notebooks
- Lire les rapports (`reports/`)
- Entraîner les modèles

Restrictions:
- ❌ Pas d’accès aux données brutes (`data/raw`)
- ❌ Pas de gestion du chiffrement
- ❌ Pas de gestion des permissions

---

## DevOps
Permissions:
- Lire / écrire dans `data/raw`
- Gérer les scripts (`scripts/`)
- Gérer le chiffrement
- Gérer les déploiements
- Maintenir la sécurité du pipeline

Restrictions:
- ❌ Pas d’édition des rapports métier

---

## Analyst
Permissions:
- Lire les rapports (`reports/`)
- Lire les résultats
- Exécuter les notebooks d’analyse
- Vérifier fairness / explainability

Restrictions:
- ❌ Pas d’accès aux scripts
- ❌ Pas d’accès aux données brutes
- ❌ Pas de déploiement