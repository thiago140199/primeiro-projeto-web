-- Schema do Banco de Dados PostgreSQL - Sistema de Recomendação de Cursos

-- Tabela de Usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    idade INTEGER NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    usuario VARCHAR(100) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'ativo'
);

-- Tabela de Cursos
CREATE TABLE IF NOT EXISTS cursos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    area VARCHAR(50) NOT NULL, -- 'software' ou 'hardware'
    nivel VARCHAR(50) NOT NULL, -- 'basico', 'intermediario', 'avancado'
    descricao TEXT NOT NULL,
    duracao VARCHAR(50),
    pre_requisitos TEXT,
    status VARCHAR(20) DEFAULT 'ativo'
);

-- Tabela de Respostas do Questionário
CREATE TABLE IF NOT EXISTS respostas_questionario (
    id SERIAL PRIMARY KEY,
    usuario_id INTEGER NOT NULL,
    interesse_area VARCHAR(50), -- 'software', 'hardware', 'ambos'
    experiencia_nivel VARCHAR(50), -- 'nenhuma', 'basica', 'intermediaria', 'avancada'
    objetivo VARCHAR(100), -- 'aprender_programar', 'manutencao_hardware', 'desenvolvimento_web', etc
    disponibilidade VARCHAR(50), -- 'tempo_integral', 'meio_periodo', 'fins_de_semana'
    conhecimento_previo TEXT,
    curso_recomendado_id INTEGER,
    data_resposta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
    FOREIGN KEY (curso_recomendado_id) REFERENCES cursos(id) ON DELETE SET NULL
);

-- Inserindo cursos básicos
INSERT INTO cursos (nome, area, nivel, descricao, duracao, pre_requisitos) VALUES
-- Cursos Básicos de Informática
('Informática Básica para Iniciantes', 'software', 'basico', 
 'Curso introdutório de informática para menores de 15 anos e iniciantes. Aprenda sobre computadores, internet, editores de texto e navegação básica.', 
 '3 meses', 'Nenhum'),

-- Cursos Básicos de Software
('Introdução à Programação', 'software', 'basico', 
 'Aprenda os fundamentos da programação com Python. Ideal para quem nunca programou.', 
 '4 meses', 'Conhecimentos básicos de informática'),

('Lógica de Programação', 'software', 'basico', 
 'Desenvolva o raciocínio lógico necessário para programar em qualquer linguagem.', 
 '3 meses', 'Conhecimentos básicos de informática'),

('Desenvolvimento Web Básico (HTML/CSS)', 'software', 'basico', 
 'Crie suas primeiras páginas web com HTML e CSS. Sem necessidade de experiência prévia.', 
 '3 meses', 'Conhecimentos básicos de informática'),

-- Cursos Intermediários de Software
('Python Intermediário', 'software', 'intermediario', 
 'Aprofunde seus conhecimentos em Python: POO, APIs, bancos de dados e frameworks.', 
 '6 meses', 'Introdução à Programação ou conhecimentos básicos em Python'),

('Desenvolvimento Web Full Stack', 'software', 'intermediario', 
 'Aprenda front-end e back-end: JavaScript, React, Node.js, Express e MongoDB.', 
 '8 meses', 'HTML/CSS e conhecimentos básicos de programação'),

('Banco de Dados e SQL', 'software', 'intermediario', 
 'Domine SQL, modelagem de dados e administração de bancos relacionais e NoSQL.', 
 '5 meses', 'Lógica de programação'),

('Java para Desenvolvimento de Aplicações', 'software', 'intermediario', 
 'Aprenda Java, POO e desenvolvimento de aplicações desktop e web.', 
 '7 meses', 'Lógica de programação ou outra linguagem'),

-- Cursos Avançados de Software
('Arquitetura de Software e Microsserviços', 'software', 'avancado', 
 'Projete sistemas escaláveis com arquitetura limpa, microsserviços e cloud computing.', 
 '10 meses', 'Experiência em desenvolvimento full stack'),

('Inteligência Artificial e Machine Learning', 'software', 'avancado', 
 'Mergulhe no mundo da IA: algoritmos de ML, deep learning, redes neurais e projetos práticos.', 
 '12 meses', 'Python intermediário e matemática avançada'),

('Segurança da Informação e Ethical Hacking', 'software', 'avancado', 
 'Aprenda sobre cibersegurança, testes de penetração, criptografia e proteção de sistemas.', 
 '10 meses', 'Redes de computadores e programação'),

('DevOps e Cloud Engineering', 'software', 'avancado', 
 'Domine práticas DevOps, CI/CD, Docker, Kubernetes, AWS, Azure e automação.', 
 '9 meses', 'Linux, programação e conhecimentos em redes'),

-- Cursos Básicos de Hardware
('Montagem e Manutenção de Computadores', 'hardware', 'basico', 
 'Aprenda a montar, desmontar e fazer manutenção preventiva e corretiva em PCs.', 
 '4 meses', 'Conhecimentos básicos de informática'),

('Eletrônica Básica e Circuitos', 'hardware', 'basico', 
 'Fundamentos de eletrônica: componentes, circuitos, leitura de esquemas e soldagem.', 
 '5 meses', 'Conhecimentos básicos de matemática'),

-- Cursos Intermediários de Hardware
('Redes de Computadores', 'hardware', 'intermediario', 
 'Aprenda sobre topologias, protocolos TCP/IP, configuração de redes e cabeamento estruturado.', 
 '6 meses', 'Montagem e manutenção de computadores'),

('Administração de Servidores Linux', 'hardware', 'intermediario', 
 'Configure e gerencie servidores Linux, serviços de rede e segurança de sistemas.', 
 '7 meses', 'Conhecimentos básicos de Linux e redes'),

('Manutenção de Notebooks e Dispositivos Móveis', 'hardware', 'intermediario', 
 'Técnicas avançadas de reparo em notebooks, tablets e smartphones.', 
 '5 meses', 'Montagem e manutenção de computadores'),

-- Cursos Avançados de Hardware
('Arquitetura de Computadores e Sistemas Embarcados', 'hardware', 'avancado', 
 'Entenda a arquitetura interna de processadores, memória e desenvolva sistemas embarcados.', 
 '10 meses', 'Eletrônica e programação básica'),

('IoT - Internet das Coisas', 'hardware', 'avancado', 
 'Projete e implemente soluções IoT com Arduino, Raspberry Pi, sensores e conectividade.', 
 '8 meses', 'Eletrônica, programação e redes'),

('Infraestrutura de Data Centers', 'hardware', 'avancado', 
 'Planejamento, implementação e gestão de data centers corporativos e cloud infrastructure.', 
 '12 meses', 'Redes avançadas e administração de servidores'),

('Certificação em Redes (CCNA/CCNP)', 'hardware', 'avancado', 
 'Prepare-se para certificações Cisco: roteamento, switching, segurança e troubleshooting avançado.', 
 '10 meses', 'Redes de computadores e experiência prática');

-- Índices para otimização de consultas
CREATE INDEX IF NOT EXISTS idx_usuarios_email ON usuarios(email);
CREATE INDEX IF NOT EXISTS idx_cursos_area_nivel ON cursos(area, nivel);
CREATE INDEX IF NOT EXISTS idx_respostas_usuario ON respostas_questionario(usuario_id);

-- Comentários nas tabelas (opcional, mas recomendado)
COMMENT ON TABLE usuarios IS 'Armazena os dados dos usuários cadastrados no sistema';
COMMENT ON TABLE cursos IS 'Catálogo de cursos disponíveis de tecnologia';
COMMENT ON TABLE respostas_questionario IS 'Histórico de respostas e recomendações dos usuários';
