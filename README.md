# Estimation des multiplicateurs budgétaires pour le Sénégal

Mémoire de Groupe de Travail (GT), réalisé par des élèves Ingénieurs Statisticiens Économistes (ISE) en fin de formation à l'ENSAE Pierre Ndiaye.

**Autrices :** Ndeye Ramatoulaye Ndoye FALL et Aïssatou Sega DIALLO

**Échéance visée :** 15 janvier 2027

## Contexte

La politique budgétaire (dépenses publiques et recettes fiscales) est l'un des principaux leviers de l'État pour soutenir l'activité. Au Sénégal, la question de son efficacité est particulièrement actuelle : l'audit de la Cour des comptes (février 2025, période 2019 à mars 2024) a fortement révisé à la hausse le déficit, qui passe pour 2023 de 4,90 % (selon le TOFE) à 12,30 % du PIB, ce qui réduit les marges de manœuvre budgétaires et impose la prudence sur les données antérieures. L'exploitation des hydrocarbures modifie aussi la dynamique de la croissance : au troisième trimestre 2026, le PIB progresse de 6,0 % en glissement annuel, et de 6,7 % hors hydrocarbures (ANSD).

Dans ce contexte, il importe de mesurer ce que rapporte à l'économie un franc de dépense publique, et ce que lui coûte un franc d'impôt supplémentaire.

## Question de recherche

Quel est l'effet des dépenses publiques et des recettes fiscales sur la croissance du PIB réel au Sénégal, et quelle est la valeur des multiplicateurs budgétaires ?

## Objectifs

1. Décrire l'évolution de l'activité et des finances publiques.
2. Estimer les multiplicateurs des dépenses et des recettes à court et moyen terme.
3. Comparer, si les données le permettent, dépenses courantes et dépenses d'investissement.
4. Formuler des recommandations de politique économique.

## Plan du mémoire

1. Introduction générale
2. Cadre conceptuel et revue de la littérature
3. Analyse descriptive du contexte économique et des finances publiques du Sénégal
4. Données et méthodologie d'estimation
5. Résultats et discussion
6. Conclusion et recommandations

## Données

Fréquence trimestrielle. La période commune sera fixée selon la couverture des données budgétaires.

| Variable | Source | Remarque |
|---|---|---|
| PIB réel | ANSD, comptes nationaux trimestriels, base 2021 | 2014 T1 à 2026 T3 (51 trimestres), série corrigée des variations saisonnières |
| Dépenses publiques | TOFE (Trésor, DPEE) | couverture trimestrielle à vérifier |
| Recettes fiscales nettes | TOFE (Trésor, DPEE) | couverture trimestrielle à vérifier |
| Contrôles envisagés | ANSD, BCEAO, Banque mondiale, FMI | prix, taux directeur, dette publique, indicatrices Covid et hydrocarbures |

Source du PIB : https://www.ansd.sn/Indicateur/produit-interieur-brut-trimestriel-base-2021

## Méthodologie envisagée

Modèles VAR / SVAR, ARDL et projections locales. Le choix final dépendra des propriétés des séries et de la taille de l'échantillon, qui impose un modèle parcimonieux.

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `ressources/` | toutes les données brutes collectées, gardées telles quelles |
| `data/` | la base de données unique sur laquelle portent les estimations |
| `scripts/` | code de préparation des données et d'estimation |
| `output/` | tableaux et graphiques |
| `documents/` | le mémoire et ses versions |
| `revue/` | articles et notes de la revue de littérature |
