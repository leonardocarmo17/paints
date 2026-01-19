import json
import requests
from bs4 import BeautifulSoup
import time

# Carregar o arquivo JSON original
with open('garage_paints.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

def extract_protections(html_content):
    """Extrai as proteções do HTML da página"""
    soup = BeautifulSoup(html_content, 'html.parser')
    protections = []
    
    # Procurar pela tabela de proteções
    tables = soup.find_all('table')
    for table in tables:
        rows = table.find_all('tr')
        for row in rows:
            # Procura por células com proteção
            text = row.get_text().strip()
            if '%' in text:
                # Limpar e adicionar a proteção
                protection_line = text.strip()
                if protection_line and protection_line != 'Protection':
                    protections.append(protection_line)
    
    return protections if protections else ["No protection"]

def fetch_paint_details(url, paint_name):
    """Faz a requisição e extrai detalhes da pintura"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            # Extrair proteções
            protections = extract_protections(response.text)
            
            return {
                'status': 'success',
                'protections': protections
            }
        else:
            return {'status': 'error', 'protections': ["No protection"]}
    except Exception as e:
        print(f"    Erro ao processar {paint_name}: {str(e)}")
        return {'status': 'error', 'protections': ["No protection"]}

# Preparar dados consolidados
consolidated_data = {
    'garage_paints': [],
    'metadata': {
        'total_paints': len(data['garage_paints']),
        'source': 'https://wiki.pro-tanki.com/en/Paints',
        'created_at': '2026-01-18',
        'description': 'Todas as tintas de garagem do Pro Tanki com proteções detalhadas'
    }
}

# Processar cada pintura
print(f"Processando {len(data['garage_paints'])} pinturas...")
print("=" * 80)

for idx, paint in enumerate(data['garage_paints'], 1):
    paint_name = paint['name']
    url = paint['url']
    
    print(f"[{idx:2d}/{len(data['garage_paints'])}] {paint_name:20s} ", end='', flush=True)
    
    # Fazer a requisição
    details = fetch_paint_details(url, paint_name)
    
    # Combinar dados originais com novos dados
    complete_paint_data = {
        'id': paint['id'],
        'name': paint_name,
        'price': paint['price'],
        'currency': paint['currency'],
        'rank': paint.get('rank', ''),
        'protection': paint.get('protection', 'No protection'),
        'protection_percentage': paint.get('protection_percentage', 0),
        'protections': details.get('protections', ["No protection"]),
        'description': paint.get('description', ''),
        'url': url
    }
    
    consolidated_data['garage_paints'].append(complete_paint_data)
    
    if details.get('status') == 'success':
        print("✓")
    else:
        print("✗")
    
    # Delay pequeno para não sobrecarregar
    time.sleep(0.1)

# Salvar arquivo consolidado
output_file = 'garage_paints_completo.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(consolidated_data, f, ensure_ascii=False, indent=2)

print("=" * 80)
print(f"✓ Processamento concluído!")
print(f"✓ Arquivo criado: {output_file}")
print(f"✓ Total de pinturas: {len(consolidated_data['garage_paints'])}")
