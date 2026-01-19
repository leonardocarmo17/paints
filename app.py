from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__, template_folder='.', static_folder='.')
CORS(app)

# Carregar dados das pinturas
def load_paints():
    with open('paints.json', 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def index():
    """Retorna a página principal"""
    return render_template('index.html')

@app.route('/api/paints')
def get_paints():
    """API para obter todas as pinturas"""
    try:
        paints = load_paints()
        return jsonify(paints)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/turrets')
def get_turrets():
    """API para obter todas as torretas"""
    turrets = {
        "turrets": [
            {"name": "Smoky", "url": "https://wiki.pro-tanki.com/en/images/b/b0/Smoky.png"},
            {"name": "Firebird", "url": "https://wiki.pro-tanki.com/en/images/3/39/Firebird.png"},
            {"name": "Twins", "url": "https://wiki.pro-tanki.com/en/images/b/be/Twins.png"},
            {"name": "Railgun", "url": "https://wiki.pro-tanki.com/en/images/a/ab/Railgun.png"},
            {"name": "Isida", "url": "https://wiki.pro-tanki.com/en/images/6/6c/Isida.png"},
            {"name": "Thunder", "url": "https://wiki.pro-tanki.com/en/images/3/3d/Thunder.png"},
            {"name": "Hammer", "url": "https://wiki.pro-tanki.com/en/images/f/f9/Hammer_rez.png"},
            {"name": "Freeze", "url": "https://wiki.pro-tanki.com/en/images/0/00/Freeze.png"},
            {"name": "Rico", "url": "https://wiki.pro-tanki.com/en/images/8/87/Ricochet.png"},
            {"name": "Vulcan", "url": "https://wiki.pro-tanki.com/en/images/f/fb/Vulcan_rez.png"},
            {"name": "Shaft", "url": "https://wiki.pro-tanki.com/en/images/6/60/Shaft.png"}
        ]
    }
    return jsonify(turrets)

@app.route('/api/paints/<int:paint_id>')
def get_paint(paint_id):
    """API para obter uma pintura específica"""
    try:
        paints = load_paints()
        paint = paints['paints'][paint_id] if paint_id < len(paints['paints']) else None
        
        if paint:
            return jsonify(paint)
        else:
            return jsonify({'error': 'Pintura não encontrada'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/paints/search/<query>')
def search_paints(query):
    """API para buscar pinturas por nome"""
    try:
        paints = load_paints()
        results = [paint for paint in paints['paints'] if query.lower() in paint['name'].lower()]
        return jsonify({'results': results})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/paints/weapon/<weapon>')
def get_paints_by_weapon(weapon):
    """API para obter pinturas que protegem contra uma arma específica"""
    try:
        paints = load_paints()
        results = []
        
        for paint in paints['paints']:
            if paint.get('protection'):
                for prot in paint['protection']:
                    if weapon.lower() in prot.lower():
                        results.append(paint)
                        break
        
        return jsonify({'weapon': weapon, 'results': results})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 80)
    print("🎨 Servidor Pro Tanki - Galeria de Pinturas")
    print("=" * 80)
    print("\n✓ Servidor rodando em: http://localhost:5000")
    print("\n📚 Endpoints disponíveis:")
    print("   GET  http://localhost:5000/                    - Página principal")
    print("   GET  http://localhost:5000/api/paints          - Lista todas as pinturas")
    print("   GET  http://localhost:5000/api/turrets         - Lista todas as torretas")
    print("   GET  http://localhost:5000/api/paints/<id>     - Obtém uma pintura específica")
    print("   GET  http://localhost:5000/api/paints/search/<query> - Busca por nome")
    print("   GET  http://localhost:5000/api/paints/weapon/<weapon> - Busca por arma")
    print("\n💡 Exemplos:")
    print("   http://localhost:5000/api/paints/search/Clay")
    print("   http://localhost:5000/api/paints/weapon/Thunder")
    print("\n⚠️  Pressione Ctrl+C para parar o servidor")
    print("=" * 80 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
