# Documento de Especificação de Requisitos (DER)

## 1. Introdução

### 1.1 Objetivo

Este documento descreve o escopo, os usuários, as dependências e os requisitos do sistema de automação do processo de admissão. Ele servirá como referência para o planejamento, a prototipação e o desenvolvimento orientado a especificações (*spec-driven development*).

### 1.2 Público-alvo

- Desenvolvedores;
- demais colaboradores envolvidos no projeto.

## 2. Visão geral e escopo

O sistema apoiará o processo de admissão por meio da captura e classificação de mensagens, extração e validação de dados e documentos, integração com sistemas externos e acompanhamento das etapas. As ações e os resultados deverão permanecer disponíveis para auditoria humana.

### 2.1 Incluído no escopo

- Capturar e processar mensagens de uma caixa de e-mail, incluindo seus anexos;
- identificar mensagens relacionadas à admissão com base no assunto (*subject*);
- extrair dados pessoais e informações necessárias à admissão;
- validar documentos enviados ou disponibilizados para o processo;
- apoiar o agendamento e o acompanhamento de exames admissionais;
- verificar a validação do Atestado de Saúde Ocupacional (ASO);
- cadastrar o colaborador no sistema de admissão por meio de API;
- gerar o contrato digital e acompanhar sua assinatura;
- enviar confirmação de admissão à equipe de RH;
- utilizar modelos de linguagem (LLMs) nas tarefas de interpretação probabilística;
- permitir que pessoas auditem eventos, etapas e resultados do processo.

### 2.2 Fora do escopo

- Iniciar ou conduzir o processo seletivo;
- gerenciar os formulários preenchidos pelo colaborador;
- ser responsável por regras de negócio complexas;
- armazenar arquivos.

## 3. Usuários e responsabilidades

### Administrador

Responsável por auditar logs operacionais, cadastrar operadores e projetos, configurar regras dos projetos, gerenciar permissões, cadastrar chaves de API e configurar integrações entre sistemas.

### Operador

Funcionário responsável pelo processo de admissão. Acompanha e audita as etapas e orienta as automações.

## 4. Restrições e dependências

### 4.1 Proteção de dados

O sistema tratará dados pessoais e dados sensíveis de colaboradores. Esses dados deverão ser protegidos e ter seu acesso restrito. Seu trânsito para fora do sistema deverá ocorrer somente quando necessário às integrações por API. A visualização de dados sensíveis deverá ser ocultada conforme as permissões aplicáveis.

### 4.2 Dependências externas

- Serviço de modelo de linguagem generativa com API disponível;
- sistema ERP de Departamento Pessoal com API para cadastro de admissões;
- plataforma de gerenciamento de documentos e assinaturas;
- serviço de e-mail acessível para processamento das mensagens de admissão;
- API da clínica responsável pelos exames admissionais e pelos ASOs.

## 5. Requisitos funcionais

- **RF01 — Integração com e-mail:** conectar-se a um serviço de e-mail compatível, utilizando credenciais apropriadas, para consultar a caixa de entrada.
- **RF02 — Classificação de mensagens:** filtrar mensagens pelo assunto e identificar aquelas relacionadas a solicitações de admissão.
- **RF03 — Extração de informações:** processar o conteúdo das mensagens com IA generativa para identificar diferentes formatos de dados de admissão.
- **RF04 — Consulta a fontes de dados:** integrar-se a bancos de dados ou planilhas que contenham dados de formulários de admissão, monitorando alterações e utilizando o CPF como identificador único.
- **RF05 — Acesso a documentos:** integrar-se a serviços de armazenamento em nuvem para obter os arquivos necessários ao processamento.
- **RF06 — Validação documental:** analisar documentos com recursos de visão computacional do modelo de IA generativa.
- **RF07 — Validação do ASO:** consultar uma API para verificar a validação do Atestado de Saúde Ocupacional.
- **RF08 — Cadastro do colaborador:** integrar-se a plataformas ERP de Departamento Pessoal ou RH e cadastrar o colaborador por API.
- **RF09 — Geração e assinatura de documentos:** integrar-se a plataformas de gerenciamento documental para gerar o documento do colaborador e acompanhar sua assinatura.
- **RF10 — Gestão do fluxo:** gerenciar proceduralmente as etapas do processo de admissão.
- **RF11 — Ajuste de dados:** permitir a alteração de dados da admissão entre as etapas do processo.
- **RF12 — Controle de execução:** permitir cancelar, retomar e reprocessar etapas, além de processar mais de uma admissão para o mesmo colaborador.
- **RF13 — Auditoria de IA:** disponibilizar dados para auditoria do uso do sistema, incluindo tokens consumidos e assertividade do modelo de IA generativa.

## 6. Regras de negócio — padrão OSCs

- **RN01:** permitir o cadastro de projetos para definir fonte pagadora e centro de custo.
- **RN02:** permitir a definição de limites diários de vale-transporte por projeto.
- **RN03:** permitir a definição de limites diários de vale-refeição por projeto.
- **RN04:** permitir a definição do limite de colaboradores por função em cada projeto.
- **RN05:** permitir a definição de limite salarial inicial para determinadas funções em determinados projetos.
- **RN06:** permitir a definição de funções preestabelecidas para cada projeto.

## 7. Requisitos não funcionais

- **RNF01 — Resiliência da IA:** manter mensagens em fila para processamento posterior quando houver falha no serviço de LLM.
- **RNF02 — Resiliência da conexão:** persistir solicitações de consulta via IMAP quando houver falha de conexão e processá-las em lotes, com controle de vigência para evitar processamento excessivo.
- **RNF03 — Conferência de dados:** validar e comparar informações provenientes de diferentes fontes, considerando a solicitação de admissão como fonte principal.
- **RNF04 — Reprocessamento controlado:** realizar o pré-processamento de mensagens com base apenas no assunto e permitir o reprocessamento após o rastreamento da mensagem.
- **RNF05 — Limite de tamanho:** estabelecer um limite de tamanho em bytes para os dados processados, a fim de evitar sobrecarga do servidor e consumo excessivo de memória.
- **RNF06 — Prevenção de duplicidade:** verificar o identificador único aplicável em cada etapa de manipulação de dados ou objetos, evitando o reprocessamento de itens já tratados.

## 8. Interfaces e protótipos

Esta seção será detalhada posteriormente, com a inclusão das interfaces e dos protótipos do sistema.
