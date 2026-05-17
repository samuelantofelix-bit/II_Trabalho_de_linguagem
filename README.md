# 📦 Sistema de Gestão de Inventário — TP2

Sistema desktop de gestão de inventário desenvolvido em Python com interface gráfica, base de dados SQLite e módulo de previsão de demanda por IA.

## 🚀 Tecnologias

- **Python 3.11+**
- **CustomTkinter** — Interface gráfica
- **SQLAlchemy** — ORM e base de dados SQLite
- **scikit-learn / pandas** — Módulo de IA e análise
- **pytest** — Testes unitários

## ⚙️ Configurar o Ambiente

```bash
# 1. Clonar o repositório
git clone https://github.com/teu-utilizador/inventario_tp2.git
cd inventario_tp2

# 2. Criar e activar o ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Executar a aplicação
python main.py
```

## 📁 Estrutura do Projecto

```
inventario_tp2/
├── src/
│   ├── domain/
│   │   ├── models/          # Entidades: Produto, Categoria, ...
│   │   └── exceptions/      # Excepções customizadas
│   ├── repository/          # Padrão Repository (acesso à BD)
│   ├── services/            # Lógica de negócio
│   ├── ai/                  # Previsão de demanda
│   └── gui/
│       ├── screens/         # Ecrãs da aplicação
│       └── components/      # Componentes reutilizáveis
├── database/                # Base de dados SQLite
├── tests/                   # Testes
├── docs/                    # Diagramas e documentação
├── main.py
└── requirements.txt
```

## 🧪 Executar Testes

```bash
pytest tests/ --cov=src
```

## 👤 Autor

Desenvolvido como trabalho prático da unidade curricular.
