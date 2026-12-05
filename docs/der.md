# Documentação de Especificação de Requisitos 

## Introdução e Visão Geral

### Propósito:  
- Mapear as definições sobre o que a aplicação deve atender, quais funções ela deve realizar, e que regras de negócio devem ser implantadas. Serve de base para prototipação de ``spec-driven`` para facilitar o planejamento do desenvolvimento.  

 
 ### Escopo: 
- A aplicação deve capturar todos os emails de uma caixa de entrada, inclusive seus anexos.
- A aplicação deve ser distiguir emails pelo ``subject``.
- A aplicação raspar dados pessoais para admissão do colaborador.
- A aplicação deve validar os documentos enviados pelo colaborador.
- Marcar e gerenciar exames admissionais.
- A aplicação deve verificar se um ASO está validado.
- A aplicação deve cadastrar o colaborador no sistema de admissão por API.
- A aplicação deve gerar o contrato digital do colaborador e garantir que ele esteja assinado.
- A aplicação deve enviar um email para equipe de RH, confirmando a admissão.  
- A aplicação deve implementar o uso de LLMs no conteúdo probalístico.
- A aplicação tem que permitir que todos os eventos e etapas sejam auditados por humanos.

- A aplicação não deve dar inicio ao processo seletivo do colaborador.
- A aplicação não deve gerenciar os formulários de preenchimento do colaborador.
- A aplicação não deve ser responsável por regras de negócio complexas.  
- A aplicação não deve guardar arquivos.

### Público-alvo:
- Desenvolvedores.
- Colaboradores do projeto.

## Descrição Geral do Sistema
### Tipos de Usuários:
- Administrador: Auditoria de logs operacionais, cadastro de operadores, cadastro de projetos, manipulação de regras de projetos, gerenciamento de permissões por operadores, cadastro de chaves de API e integrações entre sistemas dentro da aplicação.
- Operadores: Funcionários responsáveis pela admissão, vão realizar e auditar todo o processo e guiar as automações.

### Restrições Gerais:
- LGPD: Dados sensíveis de colaboradores, como dados pessoais de alocação, moradia, cpf, e etc... Todos os dados devem transitar somente dentro do sistema, nenhum dado sensível deve sair para fora do sistema, somente na comunicação por API nas integrações entre sistemas. Dados sensíveis devem ser escondidos. 

### Dependências:
- Modelo de Linguagem Generativa (LLM), com disponibilidade de API.
- Plataforma de ERP para Departamento Pessoal, para cadastro de admissões por API.
- Plataforma para gerenciamento de documentos.
- Domínio de emails para processamento de comandas de admissão.
- API disponível da clínica de exame admissional para processamento de ASOs.

## Requisitos Funcionais
- RF01: Integrar-se a qualquer domínio de email, com senha de app, para processamento de toda caixa de email.
- RF02: Filtar emails da caixa de email pela assunto, retornando apenas os emails relacionados a comandas de admissão.
- RF03: Processar emails com inteligência artificial generativa, visando buscar diferentes modelos de dados de admissão.
- RF04: Integrar-se em bancos de dados ou planilhas, para raspagem de dados de formulários de admissão, com monitoramento, usando o CPF como ID UNIQUE.
- RF05: Integrar-se com storages na nuvem para adquirir os payloads dos documentos.
- RF06: Validar os documentos com visão computacional do modelo de IA generativo.  
RF07: Validar Atestado de Saúde Ocupacional por API.
- RF08: Integrar-se em plataformas ERP de Departamento Pessoal ou RH, para cadastro do colaborador no sistema por API.
- RF09: Integrar-se em plataformas de gerenciamento de documentos e assinaturas para gerar documento do colaborador para assinatura, e monitoramento da assinatura.
- RF10: Gerenciar etapas de admissão de forma procedural.
- RF11: Permitir alterar dados de admissão entre as etapas.  
- RF12: Cancelar, retomar, reprocessar etapas e fazer mais de uma admissão por colaborador.
- RF13: Possibilitar auditoria de monitoramento de uso, tokens usados e assertividade do Modelo de IA generativo.

## Regras de Negócio - Padrão OSCs
- RN01: Cadastro de projetos para gerenciamento de fonte pagadora/centro de custo.
- RN02: Limites de valores diários de Vale Transportes por Projeto.
- RN03: Limites de valores diários de Vale Refeição por Projeto.
- RN04: Limites de colaboradores por funções em projetos.
- RN05: Limite de salário-base inicial de certas funções em certos projetos.
- RN06: Funções pré-definidas pro projeto.
  

## Requisitos Não Funcionais  
- RNF01: Fila de processamento de emails, em caso de falha na LLM.
- RNF02: Persistência requisições por IMAP em caso de falha na conexão, e processamento por blocos com vigência para evitar excesso de processamento.
- RNF03: Validação e conferência por relação de diferentes fontes de dados, a fonte principal é a comanda de admissão.
- RNF04: Pré-processamento de emails somente pelo subject/assunto, reprocessamento após rastreamento.
- RNF05: Limite pré-definido de tamanho em BYTES, para evitar sobrecarga de processador do hardware/servidor ou vazamento de memória.
- RNF06: Verificação em qualquer etapa de manipulação de banco de dados ou métodos de objetos, pelo ID UNIQUE dependendo da etapa, para evitar retrabalho de objetos já processados.
- RNF07: Retry em funções puramente serveless, e retry + fila de reprocessamento para funções que dependem de integrações externas.
- RNF08: Definicação de limite de Tokens per action da IA, mapeamento completo de requisições para o modelo.
  
## Interfaces e Protótipos


