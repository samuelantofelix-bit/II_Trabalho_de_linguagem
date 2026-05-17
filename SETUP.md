# Estrutura do Projecto — Gestão de Inventário TP2

## Como Configurar o Ambiente

```bash
# 1. Criar o ambiente virtual
python -m venv venv

# 2. Activar o ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt
```

## Estrutura de Pastas (a criar ao longo do projecto)

```
inventario_tp2/
│
├── venv/                        # Ambiente virtual (não versionar)
├── requirements.txt             # Dependências do projecto
│
├── src/                         # Código fonte principal
│   ├── domain/                  # Entidades e lógica de negócio
│   │   ├── models/              # Classes de domínio (Produto, Categoria, ...)
│   │   └── exceptions/          # Excepções customizadas
│   │
│   ├── repository/              # Padrão Repository (acesso à BD)
│   ├── services/                # Serviços de negócio
│   ├── ai/                      # Módulo de previsão de demanda (IA)
│   └── gui/                     # Interface gráfica (CustomTkinter)
│       ├── screens/             # Ecrãs: Login, Dashboard, Produtos, ...
│       └── components/          # Componentes reutilizáveis
│
├── database/                    # Ficheiro SQLite e scripts SQL
├── tests/                       # Testes unitários e de integração
├── docs/                        # Diagramas UML e relatório
│   ├── diagrama_classes.mermaid
│   └── modelo_dados.md
│
└── main.py                      # Ponto de entrada da aplicação
```

## Verificar instalação

```bash
python --version   # deve ser 3.11+
pip list           # verificar pacotes instalados
```
