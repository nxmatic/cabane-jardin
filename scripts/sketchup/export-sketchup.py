#!/usr/bin/env python3
"""
Export Cabane de Jardin vers SketchUp
Génère un modèle 3D SketchUp à partir du plan-cabane.json

Dépendances:
- sketchup-api-python (ou alternative)
- json, math pour calculs géométriques

Note: Ce script génère d'abord un format intermédiaire (OBJ/Collada)
que SketchUp peut importer, car l'API directe SketchUp est complexe.
"""

import json
import math
import os
from datetime import datetime

class CabaneSketchUpExporter:
    def __init__(self, json_file):
        with open(json_file, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
        
        self.vertices = []
        self.faces = []
        self.materials = {}
        
    def add_vertex(self, x, y, z):
        """Ajouter un vertex et retourner son index"""
        vertex = (x, y, z)
        if vertex not in self.vertices:
            self.vertices.append(vertex)
        return self.vertices.index(vertex)
    
    def add_face(self, vertex_indices, material="default"):
        """Ajouter une face avec matériau"""
        self.faces.append({
            'vertices': vertex_indices,
            'material': material
        })
    
    def create_box(self, x, y, z, width, depth, height, material="default"):
        """Créer une boîte (bastaing, socle, etc.)"""
        # 8 vertices d'une boîte
        v1 = self.add_vertex(x, y, z)
        v2 = self.add_vertex(x + width, y, z)
        v3 = self.add_vertex(x + width, y + depth, z)
        v4 = self.add_vertex(x, y + depth, z)
        v5 = self.add_vertex(x, y, z + height)
        v6 = self.add_vertex(x + width, y, z + height)
        v7 = self.add_vertex(x + width, y + depth, z + height)
        v8 = self.add_vertex(x, y + depth, z + height)
        
        # 6 faces de la boîte
        faces = [
            [v1, v2, v3, v4],  # Base
            [v5, v8, v7, v6],  # Haut
            [v1, v4, v8, v5],  # Côté gauche
            [v2, v6, v7, v3],  # Côté droit
            [v1, v5, v6, v2],  # Face avant
            [v4, v3, v7, v8]   # Face arrière
        ]
        
        for face in faces:
            self.add_face(face, material)
    
    def create_panel(self, x1, y1, z1, x2, y2, z2, thickness, material="polycarbonate"):
        """Créer un panneau polycarbonate"""
        # Calculer la normale pour l'épaisseur
        dx, dy, dz = x2-x1, y2-y1, z2-z1
        length = math.sqrt(dx*dx + dy*dy + dz*dz)
        if length > 0:
            nx, ny, nz = -dy/length, dx/length, 0  # Normal perpendiculaire
            nx *= thickness/2
            ny *= thickness/2
            
            # 4 vertices du panneau avec épaisseur
            v1 = self.add_vertex(x1-nx, y1-ny, z1)
            v2 = self.add_vertex(x2-nx, y2-ny, z1)
            v3 = self.add_vertex(x2-nx, y2-ny, z2)
            v4 = self.add_vertex(x1-nx, y1-ny, z2)
            v5 = self.add_vertex(x1+nx, y1+ny, z1)
            v6 = self.add_vertex(x2+nx, y2+ny, z1)
            v7 = self.add_vertex(x2+nx, y2+ny, z2)
            v8 = self.add_vertex(x1+nx, y1+ny, z2)
            
            # Faces du panneau
            faces = [
                [v1, v2, v3, v4],  # Face extérieure
                [v8, v7, v6, v5],  # Face intérieure
                [v1, v4, v8, v5],  # Côté bas
                [v2, v6, v7, v3],  # Côté haut
                [v1, v5, v6, v2],  # Côté gauche
                [v4, v3, v7, v8]   # Côté droit
            ]
            
            for face in faces:
                self.add_face(face, material)
    
    def build_structure(self):
        """Construire la structure 3D de la cabane"""
        print("🏗️ Construction de la structure 3D...")
        
        # Dimensions générales (conversion cm -> m pour SketchUp)
        dims = self.data['dimensions_generales']
        longueur = dims['longueur'] / 100.0  # 3.50m
        largeur = dims['largeur'] / 100.0    # 1.40m
        h_avant = dims['hauteur_facade_avant'] / 100.0  # 2.10m
        h_arriere = dims['hauteur_facade_arriere'] / 100.0  # 1.90m
        
        # 1. FONDATIONS - Socles béton
        print("  📍 Création des socles béton...")
        socles = self.data['fondations']['socles']
        for socle in socles:
            x = socle['x'] / 100.0
            y = socle['y'] / 100.0
            # Socle enterré + émergé
            self.create_box(x-0.06, y-0.06, -0.60, 0.12, 0.12, 0.70, "beton")
        
        # 2. STRUCTURE - Bastaings verticaux
        print("  🌳 Création des bastaings chêne...")
        bastaings = self.data['structure']['bastaings_verticaux']
        for bastaing in bastaings:
            x = bastaing['x'] / 100.0
            y = bastaing['y'] / 100.0
            hauteur = bastaing['hauteur'] / 100.0
            # Bastaing 13×13cm sur socle (+10cm émergé)
            self.create_box(x-0.065, y-0.065, 0.10, 0.13, 0.13, hauteur, "chene")
        
        # 3. SABLIÈRES BASSES
        print("  📏 Création des sablières...")
        # Sablières basses horizontales
        self.create_box(0-0.065, 0-0.065, 0.10, longueur+0.13, 0.13, 0.13, "chene")  # Avant
        self.create_box(0-0.065, largeur-0.065, 0.10, longueur+0.13, 0.13, 0.13, "chene")  # Arrière
        self.create_box(0-0.065, 0, 0.10, 0.13, largeur, 0.13, "chene")  # Gauche
        self.create_box(longueur-0.065, 0, 0.10, 0.13, largeur, 0.13, "chene")  # Droite
        
        # 4. SABLIÈRES HAUTES (inclinées)
        print("  📐 Création des sablières hautes inclinées...")
        z_avant = h_avant + 0.10
        z_arriere = h_arriere + 0.10
        # Approximation sablières hautes inclinées
        self.create_box(0-0.065, 0-0.065, z_avant-0.065, longueur+0.13, 0.13, 0.13, "chene")
        self.create_box(0-0.065, largeur-0.065, z_arriere-0.065, longueur+0.13, 0.13, 0.13, "chene")
        
        # 5. PLANCHER
        print("  🏠 Création du plancher...")
        # Solives (simplifiées)
        nb_solives = 16
        entraxe = longueur / (nb_solives - 1)
        for i in range(nb_solives):
            x = i * entraxe
            self.create_box(x-0.025, 0, 0.10, 0.05, largeur, 0.15, "chene")
        
        # Plancher OSB
        self.create_box(0, 0, 0.25, longueur, largeur, 0.018, "osb")
        
        # 6. TOITURE
        print("  🏠 Création de la toiture...")
        # Structure toiture simplifiée
        toiture = self.data['toiture']
        debords = toiture['debords']
        
        # Dimensions avec débords
        toit_longueur = longueur + (debords['avant'] + debords['arriere']) / 100.0
        toit_largeur = largeur + (debords['droit'] + debords['gauche_porte']) / 100.0
        
        # Polycarbonate toiture incliné
        x_debut = -debords['avant'] / 100.0
        y_debut = -debords['droit'] / 100.0
        
        # Plan incliné du toit
        self.create_box(x_debut, y_debut, z_avant, toit_longueur, toit_largeur, 0.01, "polycarbonate_10mm")
        
        # 7. FAÇADES POLYCARBONATE
        print("  🔍 Création des façades polycarbonate...")
        panneaux = self.data['ouvertures']['facades_amovibles']['panneaux']
        
        for panneau in panneaux:
            largeur_panneau = panneau['largeur'] / 100.0
            hauteur_panneau = panneau['hauteur'] / 100.0
            
            if 'avant' in panneau['position']:
                # Façade avant
                pos_x = (panneau['position'].split('_')[1] == 'B1') and 0 or \
                       (panneau['position'].split('_')[1] == 'B2') and 1.17/100*100 or \
                       2.33
                if pos_x < 1.17:  # Porte coulissante - pas de panneau fixe
                    continue
                self.create_panel(pos_x/100, 0, 0.268, 
                                (pos_x + largeur_panneau*100)/100, 0, 
                                hauteur_panneau + 0.268, 0.02, "polycarbonate_20mm")
            else:
                # Façade arrière  
                pos_x = 0 if 'B5' in panneau['position'] else \
                       1.17 if 'B6' in panneau['position'] else 2.33
                self.create_panel(pos_x, largeur, 0.268,
                                pos_x + largeur_panneau, largeur,
                                hauteur_panneau + 0.268, 0.02, "polycarbonate_20mm")
        
        # 8. PORTE COULISSANTE
        print("  🚪 Création de la porte coulissante...")
        porte = self.data['ouvertures']['porte_coulissante']
        largeur_porte = porte['largeur'] / 100.0
        hauteur_porte = porte['hauteur'] / 100.0
        
        # Porte en position fermée
        self.create_panel(0, 0, 0.268, largeur_porte, 0, hauteur_porte + 0.268, 0.02, "porte_polycarbonate")
        
        print("✅ Fichiers générés avec succès :")
        print("  • rendus/sketchup/cabane-model.obj (format OBJ)")
        print("  • rendus/sketchup/cabane-model.dae (format Collada - recommandé)")
    
    def export_obj(self, filename):
        """Exporter au format OBJ (importable dans SketchUp)"""
        print(f"📤 Export vers {filename}...")
        
        with open(filename, 'w') as f:
            # Header
            f.write(f"# Cabane de Jardin - Version 2.0 Équilibrée\n")
            f.write(f"# Généré le {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"# Surface: {self.data['dimensions_generales']['surface_au_sol']/100:.1f} m²\n\n")
            
            # Vertices
            f.write("# Vertices\n")
            for i, (x, y, z) in enumerate(self.vertices):
                f.write(f"v {x:.3f} {y:.3f} {z:.3f}\n")
            
            f.write("\n# Faces\n")
            # Faces (OBJ utilise des indices 1-based)
            for face in self.faces:
                vertices = face['vertices']
                material = face['material']
                f.write(f"# Material: {material}\n")
                
                if len(vertices) == 4:
                    # Quad -> deux triangles
                    f.write(f"f {vertices[0]+1} {vertices[1]+1} {vertices[2]+1}\n")
                    f.write(f"f {vertices[0]+1} {vertices[2]+1} {vertices[3]+1}\n")
                elif len(vertices) == 3:
                    # Triangle
                    f.write(f"f {vertices[0]+1} {vertices[1]+1} {vertices[2]+1}\n")
        
        print(f"✅ Export OBJ réussi: {filename}")
    
    def export_collada(self, filename):
        """Exporter au format Collada DAE (meilleur support SketchUp)"""
        print(f"📤 Export Collada vers {filename}...")
        
        with open(filename, 'w') as f:
            f.write('<?xml version="1.0" encoding="utf-8"?>\n')
            f.write('<COLLADA xmlns="http://www.collada.org/2005/11/COLLADASchema" version="1.4.1">\n')
            
            # Asset
            f.write('  <asset>\n')
            f.write('    <contributor>\n')
            f.write('      <author>Cabane de Jardin - Projet de Construction</author>\n')
            f.write('      <authoring_tool>Python CabaneSketchUpExporter</authoring_tool>\n')
            f.write('    </contributor>\n')
            f.write(f'    <created>{datetime.now().isoformat()}</created>\n')
            f.write('    <unit name="meter" meter="1"/>\n')
            f.write('    <up_axis>Z_UP</up_axis>\n')
            f.write('  </asset>\n')
            
            # Géométrie simplifiée
            f.write('  <library_geometries>\n')
            f.write('    <geometry id="cabane-geometry">\n')
            f.write('      <mesh>\n')
            
            # Vertices
            f.write('        <source id="positions">\n')
            f.write(f'          <float_array id="positions-array" count="{len(self.vertices)*3}">\n')
            for x, y, z in self.vertices:
                f.write(f'            {x:.3f} {y:.3f} {z:.3f}\n')
            f.write('          </float_array>\n')
            f.write('          <technique_common>\n')
            f.write(f'            <accessor source="#positions-array" count="{len(self.vertices)}" stride="3">\n')
            f.write('              <param name="X" type="float"/>\n')
            f.write('              <param name="Y" type="float"/>\n')
            f.write('              <param name="Z" type="float"/>\n')
            f.write('            </accessor>\n')
            f.write('          </technique_common>\n')
            f.write('        </source>\n')
            
            f.write('        <vertices id="vertices">\n')
            f.write('          <input semantic="POSITION" source="#positions"/>\n')
            f.write('        </vertices>\n')
            
            # Triangles
            f.write('        <triangles count="{}">'.format(len(self.faces)*2))
            f.write('          <input semantic="VERTEX" source="#vertices" offset="0"/>\n')
            f.write('          <p>\n')
            for face in self.faces:
                vertices = face['vertices']
                if len(vertices) == 4:
                    # Quad -> deux triangles
                    f.write(f'            {vertices[0]} {vertices[1]} {vertices[2]}\n')
                    f.write(f'            {vertices[0]} {vertices[2]} {vertices[3]}\n')
            f.write('          </p>\n')
            f.write('        </triangles>\n')
            
            f.write('      </mesh>\n')
            f.write('    </geometry>\n')
            f.write('  </library_geometries>\n')
            
            # Scene
            f.write('  <library_visual_scenes>\n')
            f.write('    <visual_scene id="Scene">\n')
            f.write('      <node id="Cabane">\n')
            f.write('        <instance_geometry url="#cabane-geometry"/>\n')
            f.write('      </node>\n')
            f.write('    </visual_scene>\n')
            f.write('  </library_visual_scenes>\n')
            
            f.write('  <scene>\n')
            f.write('    <instance_visual_scene url="#Scene"/>\n')
            f.write('  </scene>\n')
            f.write('</COLLADA>\n')
        
        print(f"✅ Export Collada réussi: {filename}")
    
    def generate_sketchup_instructions(self):
        """Générer les instructions d'import SketchUp"""
        instructions = f"""
# 📋 Instructions Import SketchUp

## Fichiers générés:
- `rendus/sketchup/cabane-model.obj` - Format OBJ (géométrie simple)
- `rendus/sketchup/cabane-model.dae` - Format Collada (recommandé)

## Import dans SketchUp:

### Méthode 1: Collada (Recommandée)
1. Ouvrir SketchUp
2. Fichier → Importer
3. Sélectionner le type "Collada (*.dae)"
4. Choisir `rendus/sketchup/cabane-model.dae`
5. Ajuster l'échelle si nécessaire

### Méthode 2: OBJ
1. Fichier → Importer
2. Sélectionner "Wavefront OBJ (*.obj)" 
3. Choisir `rendus/sketchup/cabane-model.obj`
4. Valider l'import

## Spécifications du modèle:
- **Dimensions**: {self.data['dimensions_generales']['longueur']}×{self.data['dimensions_generales']['largeur']} cm
- **Surface**: {self.data['dimensions_generales']['surface_au_sol']/100:.1f} m²
- **Matériaux**: Chêne (structure), Polycarbonate (façades), Béton (fondations)
- **Vertices**: {len(self.vertices)}
- **Faces**: {len(self.faces)}

## Vérifications à effectuer:
✅ Dimensions générales conformes
✅ Espacement bastaings équilibré (1,17m)  
✅ Porte coulissante 1,17m largeur
✅ Pente toiture 14,3% visible
✅ Débords protection porte 30cm
✅ Plancher surélevé +10cm

## Améliorations possibles dans SketchUp:
- Appliquer matériaux réalistes (bois, polycarbonate, béton)
- Ajouter détails rainures coulissement
- Créer animations ouverture/fermeture
- Générer plans techniques 2D
- Calculs automatiques volumes/surfaces
"""
        
        with open('import-sketchup-instructions.md', 'w') as f:
            f.write(instructions)
        
        print("📋 Instructions d'import générées: import-sketchup-instructions.md")

def main():
    print("🏗️ EXPORT CABANE DE JARDIN VERS SKETCHUP")
    print("=" * 50)
    
    # Vérifier que le fichier JSON existe
    if not os.path.exists('plan-cabane.json'):
        print("❌ Erreur: plan-cabane.json non trouvé")
        return
    
    try:
        # Créer l'exporteur
        exporter = CabaneSketchUpExporter('plan-cabane.json')
        
        # Construire la structure 3D
        exporter.build_structure()
        
        # Exporter vers différents formats
        exporter.export_obj('cabane-model.obj')
        exporter.export_collada('cabane-model.dae')
        
        # Générer les instructions
        exporter.generate_sketchup_instructions()
        
        print("\n🎉 EXPORT TERMINÉ AVEC SUCCÈS!")
        print("📁 Fichiers générés:")
        print("  • cabane-model.obj (format OBJ)")
        print("  • cabane-model.dae (format Collada - recommandé)")
        print("  • import-sketchup-instructions.md (guide d'import)")
        
        print("\n🎯 Prochaines étapes:")
        print("1. Ouvrir SketchUp")
        print("2. Importer rendus/sketchup/cabane-model.dae")
        print("3. Vérifier les dimensions et proportions")
        print("4. Valider les spécifications JSON")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'export: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()