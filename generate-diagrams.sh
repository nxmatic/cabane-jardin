#!/bin/bash
# Script de génération et validation des diagrammes PlantUML pour la cabane

echo "🏗️ Génération et validation des diagrammes de la cabane..."

# Créer le dossier images s'il n'existe pas
mkdir -p images

# Nettoyer les anciens fichiers
rm -f images/diagram_*.puml images/diagram_*.svg 2>/dev/null

echo "📐 Extraction des diagrammes depuis cabane-jardin.adoc..."

# Extraction des diagrammes avec des noms plus explicites
awk '
BEGIN { 
    in_plantuml = 0
    file_counter = 1
    diagram_names["Vue en Plan"] = "plan-dessus"
    diagram_names["Élévation Façade Avant"] = "elevation-avant"  
    diagram_names["Élévation Façade Arrière"] = "elevation-arriere"
    diagram_names["Coupe Longitudinale"] = "coupe-longitudinale"
    diagram_names["Système d'\''Ouverture"] = "systeme-ouverture"
    diagram_names["Détail Système"] = "detail-coulissement"
    diagram_names["Schéma Bastaings"] = "schema-bastaings"
    diagram_names["Gestion Eaux"] = "gestion-eaux"
    current_section = ""
}

# Capturer le nom de la section
/^=== / { 
    current_section = $0
    gsub(/^=== /, "", current_section)
    next 
}

# Détecter le début d'\''un bloc PlantUML
/^\[plantuml\]/ { 
    in_plantuml = 1
    next 
}

# Détecter le début du code PlantUML
/^----$/ && in_plantuml == 1 { 
    in_plantuml = 2
    # Déterminer le nom du fichier basé sur la section
    filename_base = "diagram_" sprintf("%02d", file_counter)
    for (key in diagram_names) {
        if (index(current_section, key) > 0) {
            filename_base = diagram_names[key]
            break
        }
    }
    filename = sprintf("images/%s.puml", filename_base)
    svg_filename = sprintf("images/%s.svg", filename_base)
    next 
}

# Capturer le contenu PlantUML
/^@startuml/ && in_plantuml == 2 { 
    print $0 > filename
    in_plantuml = 3
    next
}

in_plantuml == 3 {
    if (/^@enduml/) {
        print $0 >> filename
        close(filename)
        printf "✓ Extrait: %-30s → %s\n", filename, svg_filename
        
        # Générer le SVG et vérifier les erreurs
        cmd = "plantuml -tsvg " filename " 2>&1"
        cmd | getline result
        close(cmd)
        
        if (system("test -f " svg_filename) == 0) {
            print "  ✅ SVG généré avec succès"
        } else {
            print "  ❌ Erreur génération SVG:", result
        }
        
        file_counter++
        in_plantuml = 0
    } else {
        print $0 >> filename
    }
    next
}

# Fin du bloc PlantUML
/^----$/ && in_plantuml == 2 { 
    in_plantuml = 0
    next 
}
' cabane-jardin.adoc

echo ""
echo "📊 Résumé de la génération :"
svg_count=$(ls images/*.svg 2>/dev/null | wc -l | tr -d ' ')
puml_count=$(ls images/*.puml 2>/dev/null | wc -l | tr -d ' ')

echo "  • $puml_count diagrammes extraits"
echo "  • $svg_count fichiers SVG générés"

if [ "$svg_count" -gt 0 ]; then
    echo ""
    echo "📁 Fichiers générés :"
    ls -la images/*.svg | awk '{print "  " $9 " (" $5 " bytes)"}'
    
    echo ""
    echo "🔍 Pour visualiser :"
    echo "  • Preview AsciiDoc : Kroki (en ligne)"
    echo "  • Validation locale : Ouvrir les fichiers SVG"
    echo "  • Test individuel : plantuml -tsvg images/nom-du-fichier.puml"
fi

echo ""
echo "✅ Génération terminée !"