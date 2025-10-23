
= Instructions Import SketchUp 🏗️
:doctype: article
:author: Projet Cabane
:date: 2025-10-23
:toc: left
:toclevels: 3
:toc-title: Navigation
:numbered:
:icons: font

== Introduction

Ce document décrit la procédure d'importation des modèles 3D générés par le script `export-sketchup.py` dans SketchUp pour validation et développement des spécifications techniques.

== Fichiers Générés

Le script produit deux formats de fichiers 3D dans `rendus/sketchup/` :

[cols="2,3,2"]
|===
|Format |Description |Recommandation

|*OBJ* (`cabane-model.obj`)
|Format géométrie simple, compatible universellement
|Import basique

|*Collada* (`cabane-model.dae`) 
|Format structuré avec métadonnées, optimisé SketchUp
|*Recommandé*
|===

[IMPORTANT]
====
**Gestion des versions** : Ces fichiers sont commités dans le repository pour faciliter le partage. 
Lors de modifications des spécifications, **il est essentiel de régénérer ces rendus** avec le script `export-sketchup.py` et de les committer pour maintenir la cohérence.
====

== Procédures d'Import

=== Méthode 1 : Import Collada (Recommandée)

[source,text]
----
1. Lancer SketchUp
2. Menu : Fichier → Importer
3. Type de fichier : "Collada Files (*.dae)"
3. Sélectionner : rendus/sketchup/cabane-model.dae
5. Options : Conserver échelle par défaut
6. Valider l'importation
----

[NOTE]
====
Le format Collada preserve mieux les données structurelles et facilite les manipulations ultérieures dans SketchUp.
====

=== Méthode 2 : Import OBJ (Alternative)

[source,text]
----
1. Menu : Fichier → Importer  
2. Type de fichier : "Wavefront OBJ Files (*.obj)"
3. Sélectionner : rendus/sketchup/cabane-model.obj
4. Ajuster échelle si nécessaire
5. Confirmer l'import
----

== Spécifications du Modèle

=== Dimensions Principales
[cols="2,1,3"]
|===
|Paramètre |Valeur |Vérification

|*Longueur totale*
|3,50 m
|Mesurer bastaing à bastaing extérieurs

|*Largeur totale*
|1,40 m  
|Vérifier emprise au sol

|*Surface au sol*
|4,90 m²
|Contrôle réglementaire (< 5 m²)

|*Hauteur faîtage*
|~2,20 m
|Pente toiture 14,3% appliquée
|===

=== Géométrie 3D
[cols="2,1,3"]
|===
|Élément |Quantité |Description

|*Vertices*
|348
|Points de définition géométrique

|*Faces*  
|282
|Surfaces triangulaires du maillage

|*Matériaux*
|3 types
|Chêne, Polycarbonate, Béton
|===

== Vérifications Post-Import

=== Contrôles Dimensionnels

[checklist]
* [ ] Dimensions générales : 350×140 cm conformes
* [ ] Espacement bastaings : 3 travées égales de 1,17 m  
* [ ] Largeur porte coulissante : 1,17 m
* [ ] Pente toiture : 14,3% (20 cm sur 140 cm)
* [ ] Débords protection : 30 cm côté porte
* [ ] Surélévation plancher : +10 cm (fondations)

=== Contrôles Structurels

[checklist]
* [ ] Bastaings 63×175 mm positionnés correctement
* [ ] Pannes toiture 63×100 mm alignées
* [ ] Système coulissement porte opérationnel
* [ ] Fondations béton 25×25×25 cm implantées
* [ ] Façades polycarbonate 16 mm intégrées

== Développements Possibles

=== Améliorations Visuelles

* *Matériaux réalistes* : Application textures bois chêne, polycarbonate, béton
* *Détaillage* : Ajout rainures coulissement, visserie, joints
* *Environnement* : Contexte paysager, éclairage naturel
* *Rendus* : Perspectives professionnelles pour présentation

=== Fonctionnalités Techniques

* *Animations* : Simulation ouverture/fermeture porte coulissante
* *Plans 2D* : Génération automatique élévations, coupes, détails
* *Calculs* : Volumes, surfaces, quantités matériaux
* *Variantes* : Modélisation alternatives (porte battante, toiture mono-pente)

=== Export et Partage

* *Formats compatibles* : STL, 3DS, PDF 3D
* *Réalité augmentée* : Export pour visualisation mobile
* *Impression 3D* : Maquettes d'étude à échelle réduite
* *Documentation* : Génération automatique plans techniques

== Résolution de Problèmes

=== Problèmes d'Échelle

Si les dimensions ne correspondent pas :

[source,text]
----
1. Sélectionner tout le modèle (Ctrl+A)
2. Outil : Mise à l'échelle
3. Taper dimensions réelles : 3.5m
4. Valider la transformation
----

=== Problèmes de Géométrie

* *Faces manquantes* : Vérifier intégrité du fichier source
* *Orientations incorrectes* : Utiliser outil "Orienter les faces"
* *Intersections* : Nettoyer avec "Nettoyer le modèle"

== Ressources

=== Scripts Associés
* link:../scripts/sketchup/export-sketchup.py[Script de génération] - Générateur Python du modèle
* link:../plan-cabane.json[Données source] - Spécifications JSON complètes

=== Documentation Référence  
* link:../cabane-jardin.adoc[Documentation technique] - Spécifications détaillées
* link:../images/[Diagrammes PlantUML] - Schémas techniques 2D
* * link:../rendus/svg/[Rendus SVG] - Perspectives 2D générées
* link:../rendus/sketchup/[Modèles 3D] - Fichiers SketchUp partagés

---
_Instructions créées pour optimiser l'intégration 3D du projet cabane_
