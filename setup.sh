#!/bin/bash
# Script d'initialisation de l'environnement Cabane

echo "🏗️ Initialisation environnement Cabane..."

# Vérifier si Flox est installé
if ! command -v flox &> /dev/null; then
    echo "❌ Flox n'est pas installé. Installez-le depuis https://flox.dev"
    exit 1
fi

# Activer l'environnement Flox
echo "🌱 Activation de l'environnement Flox..."
flox activate

# Vérifier PlantUML
echo "📐 Vérification PlantUML..."
if command -v plantuml &> /dev/null; then
    echo "✅ PlantUML disponible : $(which plantuml)"
    plantuml -version
else
    echo "❌ PlantUML non trouvé. L'environnement Flox n'est peut-être pas activé."
fi

# Instructions
echo ""
echo "📋 Prochaines étapes :"
echo "1. Ouvrir VS Code dans ce dossier : code ."
echo "2. Ouvrir cabane-jardin.adoc"
echo "3. Utiliser Ctrl+Shift+P → 'AsciiDoc: Open Preview'"
echo ""
echo "🔧 En cas de problème avec les diagrammes :"
echo "- Redémarrer VS Code"
echo "- Vérifier que l'environnement Flox est activé"