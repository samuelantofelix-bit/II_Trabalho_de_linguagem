-- Schema da Base de Dados — Gestão de Inventário TP2
-- SQLite

CREATE TABLE IF NOT EXISTS utilizadores (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT    NOT NULL,
    email       TEXT    NOT NULL UNIQUE,
    password_hash TEXT  NOT NULL,
    role        TEXT    NOT NULL DEFAULT 'operador', -- 'admin' ou 'operador'
    criado_em   DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categorias (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT    NOT NULL UNIQUE,
    descricao   TEXT,
    criado_em   DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS fornecedores (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT    NOT NULL,
    contacto    TEXT,
    email       TEXT,
    telefone    TEXT,
    criado_em   DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS produtos (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    nome            TEXT    NOT NULL,
    descricao       TEXT,
    preco           REAL    NOT NULL CHECK(preco >= 0),
    stock_atual     INTEGER NOT NULL DEFAULT 0,
    stock_minimo    INTEGER NOT NULL DEFAULT 5,
    categoria_id    INTEGER REFERENCES categorias(id) ON DELETE SET NULL,
    fornecedor_id   INTEGER REFERENCES fornecedores(id) ON DELETE SET NULL,
    criado_em       DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_em  DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS movimentos_stock (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id      INTEGER NOT NULL REFERENCES produtos(id) ON DELETE CASCADE,
    tipo            TEXT    NOT NULL CHECK(tipo IN ('entrada', 'saida')),
    quantidade      INTEGER NOT NULL CHECK(quantidade > 0),
    observacao      TEXT,
    utilizador_id   INTEGER REFERENCES utilizadores(id) ON DELETE SET NULL,
    criado_em       DATETIME DEFAULT CURRENT_TIMESTAMP,
    actualizado_em  DATETIME DEFAULT CURRENT_TIMESTAMP
);
