# Pro Tanki - Galeria de Pinturas com Flask

## 🚀 Como executar o servidor

### Via Terminal:

```bash
cd c:\Users\leona\Desktop\paints
C:/Users/leona/Desktop/paints/.venv/Scripts/python.exe app.py
```

### Ou simplesmente:

```bash
python app.py
```

## 📋 O que o servidor oferece:

### Página Web
- **URL**: http://localhost:5000
- Galeria visual de todas as pinturas
- Imagens e proteções listadas
- Design responsivo

### APIs REST

#### 1. Listar todas as pinturas
```
GET http://localhost:5000/api/paints
```

Exemplo de resposta:
```json
{
  "paints": [
    {
      "name": "Mirage",
      "protection": ["35% Firebird", "22% Smoky", ...],
      "url": "..."
    }
  ]
}
```

#### 2. Obter uma pintura específica
```
GET http://localhost:5000/api/paints/0
```

#### 3. Buscar pinturas por nome
```
GET http://localhost:5000/api/paints/search/Clay
GET http://localhost:5000/api/paints/search/Mirage
```

Exemplo de resposta:
```json
{
  "results": [
    {
      "name": "Clay",
      "protection": [...],
      "url": "..."
    }
  ]
}
```

#### 4. Obter pinturas que protegem contra uma arma
```
GET http://localhost:5000/api/paints/weapon/Thunder
GET http://localhost:5000/api/paints/weapon/Ricochet
```

Exemplo de resposta:
```json
{
  "weapon": "Thunder",
  "results": [
    {
      "name": "Clay",
      "protection": ["50% Rico", "20% Thunder", "30% Railgun"],
      "url": "..."
    }
  ]
}
```

## 🔧 Funcionalidades

✅ Página web responsiva com galeria de pinturas
✅ APIs REST para integração com outros aplicativos
✅ Busca por nome de pintura
✅ Filtro por tipo de arma/proteção
✅ Tratamento de erros
✅ CORS habilitado para requisições externas
✅ Debug mode habilitado para desenvolvimento

## 📚 Arquivos necessários

- `app.py` - Aplicação Flask
- `index.html` - Página web
- `paints.json` - Dados das pinturas

## 🛑 Para parar o servidor

Pressione `Ctrl+C` no terminal onde está rodando o servidor.
