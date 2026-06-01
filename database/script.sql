-- =========================================================
-- CRIAÇÃO DO BANCO DE DADOS
-- =========================================================
DROP DATABASE IF EXISTS supermercado;
CREATE DATABASE supermercado;
USE supermercado;

-- =========================================================
-- ESTRUTURA DAS TABELAS (DDL)
-- =========================================================

-- 1. USUÁRIOS
CREATE TABLE usuarios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL
);

-- 2. CATEGORIAS
CREATE TABLE categorias (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL
);

-- 3. SETORES
CREATE TABLE setores (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL
);

-- 4. FORNECEDORES
CREATE TABLE fornecedores (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    contato VARCHAR(50),
    telefone VARCHAR(20)
);

-- 5. ITENS (Com a coluna imagem e vínculo com fornecedor)
CREATE TABLE itens (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    imagem VARCHAR(255),
    categoria_id INT,
    setor_id INT,
    fornecedor_id INT,

    FOREIGN KEY (categoria_id) REFERENCES categorias(id),
    FOREIGN KEY (setor_id) REFERENCES setores(id),
    FOREIGN KEY (fornecedor_id) REFERENCES fornecedores(id) ON DELETE SET NULL
);

-- 6. LISTAS DE COMPRAS
CREATE TABLE listas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    usuario_id INT NOT NULL,
    status ENUM('Aberta', 'Finalizada') DEFAULT 'Aberta',
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- 7. ITENS DAS LISTAS
CREATE TABLE lista_itens (
    id INT PRIMARY KEY AUTO_INCREMENT,
    lista_id INT NOT NULL,
    item_id INT NOT NULL,
    quantidade INT NOT NULL DEFAULT 1,

    FOREIGN KEY (lista_id) REFERENCES listas(id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES itens(id)
);


-- =========================================================
-- INSERÇÃO DE DADOS (DML)
-- =========================================================

-- Categorias
INSERT INTO categorias (nome) VALUES
('Bebidas'),
('Limpeza'),
('Padaria'),
('Hortifruti'),
('Mercearia');

-- Setores
INSERT INTO setores (nome) VALUES
('Corredor 1'),
('Corredor 2'),
('Padaria'),
('Geladeira');

-- Fornecedores
INSERT INTO fornecedores (nome, contato, telefone) VALUES
('Distribuidora de Bebidas Alfa', 'Carlos', '(11) 99999-1111'),
('Moinho Central Alimentos', 'Ana', '(11) 99999-2222'),
('HortiFruti do Vale', 'Marcos', '(11) 99999-3333');

-- Usuários
INSERT INTO usuarios (nome, email, senha) VALUES
('Guilherme', 'gui@email.com', '123456'),
('Maria', 'maria@email.com', '654321');

-- Itens (Todos atualizados com links de imagens condizentes e de alta qualidade)
INSERT INTO itens (nome, preco, imagem, categoria_id, setor_id, fornecedor_id) VALUES
('Coca-Cola 2L', 12.99, 'https://http2.mlstatic.com/D_NQ_NP_2X_741015-MLA110951791308_052026-F.webp', 1, 4, 1),
('Pão Francês', 0.80, 'https://images.unsplash.com/photo-1608198093002-ad4e005484ec?auto=format&fit=crop&w=600&q=80', 3, 3, 2),
('Detergente', 3.50, 'https://images.tcdn.com.br/img/img_prod/1028719/detergente_ype_500ml_637_1_3ad87948aa8eabe38f077fbdcaf191d9.png', 2, 2, NULL),
('Banana', 5.99, 'https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?auto=format&fit=crop&w=600&q=80', 4, 1, 3),
('Arroz 5KG', 24.90, 'https://images.unsplash.com/photo-1586201375761-83865001e31c?auto=format&fit=crop&w=600&q=80', 5, 1, 2);

-- Listas
INSERT INTO listas (nome, usuario_id, status) VALUES
('Compra do Mês', 1, 'Aberta'),
('Churrasco', 1, 'Finalizada'),
('Café da Manhã', 2, 'Aberta');

-- Itens das Listas
INSERT INTO lista_itens (lista_id, item_id, quantidade) VALUES
(1, 1, 2),
(1, 5, 1),
(1, 3, 3),

(2, 1, 5),
(2, 2, 20),

(3, 2, 10),
(3, 4, 6);


-- =========================================================
-- CONSULTAS DE VALIDAÇÃO (QUERIES)
-- =========================================================

SELECT 
    u.nome AS usuario,
    l.nome AS lista,
    l.status AS status_lista,
    i.nome AS item,
    i.preco,
    i.imagem AS url_imagem,
    li.quantidade,
    c.nome AS categoria,
    s.nome AS setor,
    IFNULL(f.nome, 'Não Informado') AS fornecedor
FROM usuarios u
INNER JOIN listas l ON u.id = l.usuario_id
INNER JOIN lista_itens li ON l.id = li.lista_id
INNER JOIN itens i ON li.item_id = i.id
INNER JOIN categorias c ON i.categoria_id = c.id
INNER JOIN setores s ON i.setor_id = s.id
LEFT JOIN fornecedores f ON i.fornecedor_id = f.id
WHERE u.nome = 'Guilherme';

SELECT * FROM usuarios;
