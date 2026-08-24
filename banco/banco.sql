CREATE DATABASE IF NOT EXISTS `softcar`
DEFAULT CHARACTER SET utf8mb4
DEFAULT COLLATE utf8mb4_unicode_ci;

USE `softcar`;

DROP TABLE IF EXISTS `ordem_servico_itens`;
DROP TABLE IF EXISTS `ordem_servico`;
DROP TABLE IF EXISTS `servico_material`;
DROP TABLE IF EXISTS `clientes_carros`;
DROP TABLE IF EXISTS `servicos`;
DROP TABLE IF EXISTS `estoque`;
DROP TABLE IF EXISTS `carros`;
DROP TABLE IF EXISTS `clientes`;
DROP TABLE IF EXISTS `funcionarios`;

CREATE TABLE `funcionarios` (
  `id_func` INT NOT NULL AUTO_INCREMENT,
  `nome_func` VARCHAR(100) NOT NULL,
  `email_func` VARCHAR(100) NOT NULL,
  `cpf_func` CHAR(11) NOT NULL,
  `senha` VARCHAR(255) NOT NULL,
  `cargo` ENUM('lavador', 'atendente', 'gerente') NOT NULL,
  `endereco_func` VARCHAR(200) NOT NULL,
  `data_nascimento_func` DATE NOT NULL,
  `telefone_func` VARCHAR(15) NOT NULL,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id_func`),
  UNIQUE KEY `uk_func_email` (`email_func`),
  UNIQUE KEY `uk_func_cpf` (`cpf_func`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `clientes` (
  `id_cliente` INT NOT NULL AUTO_INCREMENT,
  `nome_cliente` VARCHAR(100) NOT NULL,
  `email_cliente` VARCHAR(100) NOT NULL,
  `telefone_cliente` VARCHAR(15) NOT NULL,
  `cpf` CHAR(11) NOT NULL,
  `endereco` VARCHAR(200) NOT NULL,
  `data_nascimento` DATE NULL,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id_cliente`),
  UNIQUE KEY `uk_cliente_email` (`email_cliente`),
  UNIQUE KEY `uk_cliente_cpf` (`cpf`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `carros` (
  `id_carro` INT NOT NULL AUTO_INCREMENT,
  `placa` CHAR(7) NOT NULL,
  `marca` VARCHAR(50) NOT NULL,
  `modelo` VARCHAR(60) NOT NULL,
  `cor` VARCHAR(30) NOT NULL,
  `ano` SMALLINT NULL,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id_carro`),
  UNIQUE KEY `uk_carro_placa` (`placa`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `clientes_carros` (
  `id_cliente_carro` INT NOT NULL AUTO_INCREMENT,
  `id_cliente` INT NOT NULL,
  `id_carro` INT NOT NULL,
  PRIMARY KEY (`id_cliente_carro`),
  UNIQUE KEY `uk_cliente_carro` (`id_cliente`, `id_carro`),
  CONSTRAINT `fk_clientes_carros_cliente`
    FOREIGN KEY (`id_cliente`) REFERENCES `clientes` (`id_cliente`)
    ON DELETE CASCADE,
  CONSTRAINT `fk_clientes_carros_carro`
    FOREIGN KEY (`id_carro`) REFERENCES `carros` (`id_carro`)
    ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `estoque` (
  `id_produto` INT NOT NULL AUTO_INCREMENT,
  `nome_produto` VARCHAR(100) NOT NULL,
  `tipo` VARCHAR(50) NOT NULL,
  `quantidade` INT NOT NULL DEFAULT 0,
  `preco_unitario` DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  `unidade` VARCHAR(20) NULL,
  `status` ENUM('ativo', 'inativo') NOT NULL DEFAULT 'ativo',
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id_produto`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `servicos` (
  `id_servico` INT NOT NULL AUTO_INCREMENT,
  `nome_servico` VARCHAR(100) NOT NULL,
  `descricao` TEXT NULL,
  `preco_servico` DECIMAL(10,2) NOT NULL,
  `tempo_estimado_min` INT NULL,
  `ativo` TINYINT(1) NOT NULL DEFAULT 1,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id_servico`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `servico_material` (
  `id_servico_material` INT NOT NULL AUTO_INCREMENT,
  `id_servico` INT NOT NULL,
  `id_produto` INT NOT NULL,
  `quantidade_uso` DECIMAL(10,2) NOT NULL DEFAULT 1.00,
  PRIMARY KEY (`id_servico_material`),
  UNIQUE KEY `uk_servico_material` (`id_servico`, `id_produto`),
  CONSTRAINT `fk_servico_material_servico`
    FOREIGN KEY (`id_servico`) REFERENCES `servicos` (`id_servico`)
    ON DELETE CASCADE,
  CONSTRAINT `fk_servico_material_produto`
    FOREIGN KEY (`id_produto`) REFERENCES `estoque` (`id_produto`)
    ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `ordem_servico` (
  `id_ordem` INT NOT NULL AUTO_INCREMENT,
  `id_cliente` INT NOT NULL,
  `id_carro` INT NOT NULL,
  `id_funcionario` INT NULL,
  `data_hora` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `total` DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  `status` ENUM('aberto', 'em_andamento', 'finalizado', 'cancelado') NOT NULL DEFAULT 'aberto',
  `observacoes` TEXT NULL,
  PRIMARY KEY (`id_ordem`),
  CONSTRAINT `fk_ordem_cliente`
    FOREIGN KEY (`id_cliente`) REFERENCES `clientes` (`id_cliente`)
    ON DELETE RESTRICT,
  CONSTRAINT `fk_ordem_carro`
    FOREIGN KEY (`id_carro`) REFERENCES `carros` (`id_carro`)
    ON DELETE RESTRICT,
  CONSTRAINT `fk_ordem_funcionario`
    FOREIGN KEY (`id_funcionario`) REFERENCES `funcionarios` (`id_func`)
    ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE `ordem_servico_itens` (
  `id_item` INT NOT NULL AUTO_INCREMENT,
  `id_ordem` INT NOT NULL,
  `id_servico` INT NOT NULL,
  `quantidade` INT NOT NULL DEFAULT 1,
  `preco_unitario` DECIMAL(10,2) NOT NULL,
  `subtotal` DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (`id_item`),
  CONSTRAINT `fk_item_ordem`
    FOREIGN KEY (`id_ordem`) REFERENCES `ordem_servico` (`id_ordem`)
    ON DELETE CASCADE,
  CONSTRAINT `fk_item_servico`
    FOREIGN KEY (`id_servico`) REFERENCES `servicos` (`id_servico`)
    ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `funcionarios` (
  `nome_func`, `email_func`, `cpf_func`, `senha`, `cargo`, `endereco_func`, `data_nascimento_func`, `telefone_func`
) VALUES
  ('Cleidson Barbosa', 'cleidson-barbosa@hotmail.com', '11111111101', '123456', 'atendente', 'End 1', '1990-01-01', '11999999901'),
  ('Maria Santos', 'maria@softcar.com', '22222222222', '123456', 'gerente', 'Rua A, 100', '1988-05-15', '11988887777'),
  ('Bruno Costa', 'bruno@softcar.com', '33333333333', '123456', 'lavador', 'Rua B, 200', '1991-02-20', '11977776666');

INSERT INTO `clientes` (
  `nome_cliente`, `email_cliente`, `telefone_cliente`, `cpf`, `endereco`, `data_nascimento`
) VALUES
  ('Carlos Mendes', 'carlos@email.com', '11900000001', '10000000001', 'Rua das Flores, 10', '1985-06-15'),
  ('Fernanda Lima', 'fernanda@email.com', '11900000002', '10000000002', 'Avenida Brasil, 250', '1990-12-10'),
  ('Ricardo Souza', 'ricardo@email.com', '11900000003', '10000000003', 'Travessa do Sol, 33', '1988-04-21');

INSERT INTO `carros` (
  `placa`, `marca`, `modelo`, `cor`, `ano`
) VALUES
  ('ABC1D23', 'Chevrolet', 'Onix', 'Prata', 2021),
  ('XYZ4E56', 'Toyota', 'Corolla', 'Preto', 2020),
  ('QWE7F89', 'Volkswagen', 'Gol', 'Vermelho', 2019);

INSERT INTO `clientes_carros` (`id_cliente`, `id_carro`) VALUES
  (1, 1),
  (2, 2),
  (3, 3);

INSERT INTO `estoque` (
  `nome_produto`, `tipo`, `quantidade`, `preco_unitario`, `unidade`, `status`
) VALUES
  ('Shampoo automotivo', 'produto_quimico', 30, 18.50, 'litro', 'ativo'),
  ('Cera para pintura', 'acabamento', 20, 42.00, 'litro', 'ativo'),
  ('Água de lavagem', 'limpeza', 50, 8.00, 'litro', 'ativo'),
  ('Pano microfibra', 'acessorio', 100, 12.50, 'unidade', 'ativo');

INSERT INTO `servicos` (
  `nome_servico`, `descricao`, `preco_servico`, `tempo_estimado_min`, `ativo`
) VALUES
  ('Lavagem externa simples', 'Lavagem completa da parte externa do veículo.', 60.00, 45, 1),
  ('Lavagem completa', 'Lavagem externa + interna com acabamento.', 120.00, 90, 1),
  ('Polimento e brilho', 'Polimento para recuperar brilho e remover micro riscos.', 180.00, 120, 1),
  ('Higienização interna', 'Limpeza profunda de estofados e interior.', 150.00, 100, 1);

INSERT INTO `servico_material` (`id_servico`, `id_produto`, `quantidade_uso`) VALUES
  (1, 1, 1.50),
  (1, 3, 2.00),
  (2, 1, 2.00),
  (2, 3, 3.00),
  (3, 2, 1.00),
  (4, 4, 4.00);

INSERT INTO `ordem_servico` (
  `id_cliente`, `id_carro`, `id_funcionario`, `total`, `status`, `observacoes`
) VALUES
  (1, 1, 1, 180.00, 'aberto', 'Cliente solicita atenção especial na pintura.'),
  (2, 2, 3, 120.00, 'finalizado', 'Serviço concluído com sucesso.'),
  (3, 3, 1, 60.00, 'em_andamento', 'Lavagem externa em andamento.');

INSERT INTO `ordem_servico_itens` (
  `id_ordem`, `id_servico`, `quantidade`, `preco_unitario`, `subtotal`
) VALUES
  (1, 1, 1, 60.00, 60.00),
  (1, 3, 1, 180.00, 180.00),
  (2, 2, 1, 120.00, 120.00),
  (3, 1, 1, 60.00, 60.00);

