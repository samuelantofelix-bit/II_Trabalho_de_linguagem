# Modelo de Dados — Gestão de Inventário

## Entidades Principais

### Utilizador
| Campo         | Tipo     | Restrições            |
|---------------|----------|-----------------------|
| id            | INTEGER  | PK, AUTO              |
| nome          | TEXT     | NOT NULL              |
| email         | TEXT     | UNIQUE, NOT NULL      |
| password_hash | TEXT     | NOT NULL              |
| role          | TEXT     | admin / operador      |
| criado_em     | DATETIME | DEFAULT now()         |

### Categoria
| Campo     | Tipo    | Restrições       |
|-----------|---------|------------------|
| id        | INTEGER | PK, AUTO         |
| nome      | TEXT    | UNIQUE, NOT NULL |
| descricao | TEXT    |                  |

### Fornecedor
| Campo    | Tipo    | Restrições       |
|----------|---------|------------------|
| id       | INTEGER | PK, AUTO         |
| nome     | TEXT    | NOT NULL         |
| contacto | TEXT    |                  |
| email    | TEXT    |                  |
| telefone | TEXT    |                  |

### Produto
| Campo          | Tipo    | Restrições              |
|----------------|---------|-------------------------|
| id             | INTEGER | PK, AUTO                |
| nome           | TEXT    | NOT NULL                |
| descricao      | TEXT    |                         |
| preco          | REAL    | NOT NULL, >= 0          |
| stock_atual    | INTEGER | DEFAULT 0               |
| stock_minimo   | INTEGER | DEFAULT 5               |
| categoria_id   | INTEGER | FK → Categoria          |
| fornecedor_id  | INTEGER | FK → Fornecedor         |
| criado_em      | DATETIME| DEFAULT now()           |

### MovimentoStock
| Campo       | Tipo     | Restrições              |
|-------------|----------|-------------------------|
| id          | INTEGER  | PK, AUTO                |
| produto_id  | INTEGER  | FK → Produto            |
| tipo        | TEXT     | 'entrada' / 'saida'     |
| quantidade  | INTEGER  | NOT NULL, > 0           |
| observacao  | TEXT     |                         |
| utilizador_id | INTEGER | FK → Utilizador        |
| data        | DATETIME | DEFAULT now()           |

## Relacionamentos
- Produto N:1 Categoria
- Produto N:1 Fornecedor
- MovimentoStock N:1 Produto
- MovimentoStock N:1 Utilizador
