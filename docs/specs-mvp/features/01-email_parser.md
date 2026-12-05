# Especificação de Funcionalidade - email_parser

**Status: Rascunho/Parcialmente Preenchido**
**Prioridade: Baixa**

## 1. Contexto e Objetivo:
A funcionalidade de email_parser, é responsável por fazer ao fluxo de dados desde a requisição por email, adquirindo os conteúdos da caixa de entrada, filtragem por assunto, fila de processamento para LLM, estruturação de dados para integração e cadastro no banco de dados.

## 2. User Stories e Critérios de Aceite
- **Como** Operador, **quero** iniciar o cadastro de uma admissão na esteira a partir de uma comanda recebida, **para** conduzir as etapas do processo de admissão com integridade dos dados e conferência. 
- **Dado que** A comanda já foi lançada no email e está na fila de conferência de dados contratuais para inicio do processamento 
- **Quando** o Operador aprovar a admissão para próxima etapa, deve se dar inicio ao processo de admissão, para adquirimento dos dados pessoais e conferência de documentos recebidos.
- **Então** A aplicação aguarda o recebimento dos dados pessoais e documentos por integração externa, e realiza a conferencia com o Modelo de LLM, retornando o status da conferência. 

## 3. Regras de Negócio
- Não iremos aplicar as regras de negócio ainda, etapa de rascunho.

## 4. Fluxo e Interface
1. **Captura (IMAP):** o serviço monitora a caixa de entrada via IMAP e filtra e-mails cujo assunto corresponda ao padrão de comanda de admissão.

2. **Enfileiramento de e-mails:** os e-mails filtrados são enviados para processamento.

3. **Extração via LLM:** o modelo de LLM processa o e-mail e seus anexos, estrutura os dados contratuais e salva a admissão na fila de conferência.

4. **Exibição na sidebar:** a admissão aparece na lista com o nome do colaborador e uma luz indicadora cinza apagada à esquerda, representando o status **Em conferência**. A linha segue o padrão visual do header e da sidebar.

5. **Abertura do cartão:** ao clicar na admissão, a aplicação escurece levemente o fundo e abre um cartão pequeno no centro da área principal (*main*). O cartão tem borda de `1px`, usa a paleta existente e recebe `box-shadow` no hover.

6. **Conferência dos dados:** o cartão exibe os dados contratuais do colaborador, um botão **X** no canto superior direito do header e o botão **Avançar para admissão** no canto inferior direito. O botão de avançar apresenta hover e `box-shadow`.

7. **Fechamento do cartão:** clicar no **X** ou no fundo escurecido fora do cartão fecha o cartão. Clicar dentro do cartão não o fecha.

8. **Aprovação do operador:** ao clicar em **Avançar para admissão**, a aplicação atualiza o status para **Admissão em andamento**, fecha o cartão e muda a luz indicadora da admissão na sidebar para laranja.

9. **Entrada na esteira:** após a aprovação, a admissão segue para a primeira etapa: aguardar os dados pessoais e os documentos admissionais. Essa etapa não será desenvolvida neste módulo.

## 5. Contrato Técnico (Dados e API)
1. **Extração primária do IMAP dentro da mail box:**
{
    id_mensagem = msg.uid
    assunto_mensagem = msg.subject
    remetente_mensagem = msg.from_
    data_hora_mensagem = msg.date
}

2. **Extração secundária(comanda):**
{
    id_mensagem = msg.uid
    assunto_mensagem = msg.subject
    remetente_mensagem = msg.from_
    data_hora_mensagem = msg.date
    status = str(aguardando processamento, processado, descartado, dados incompletos, dados incessiveis)
    anexos = {
        nome_arquivo = att.filename
        payload_arquivo = att.payload
        id_arquivo = att.content_id
        tipo_arquivo = att.content_type
        tamanho_arquivo = att.size
    }
}

3. **Colaborador:**
{
    id: int
    nome: str
    cpf: string
    data_nascimento: date
    email_contato: string
    telefone_contato: string
    criado_em: date
    atualizado_em: date
}

4. **Admissão:**
{
    admissao_id: int
    colaborador_id: int
    cargo: string
    vr_dia: float
    carga_horaria: float
    projeto: string
    cnpj: string
    estado: string
    tipo_contrato: string
    modelo_trabalho: string (hibrido, presencial, homeoffice, externo)
    local_trabalho: string
    status: string (aguardando aprovação, cancelada, em andamento, concluída)
    criado_em: date
    atualizado_em: date
}

## 6. Edge Cases
1. **Captura de Emails:**
- Email duplicado: caracterizar emails já processados pelo message.id, nunca reprocessar emails que já estão no banco de dados como lidos(Comandas que não estão com status aguardando processamento).
- Assunto valido com corpo vazio ou sem mudança: Validação na segunda extração, se o conteudo estiver vazio, descarta, com dados incompletos, status de dados INCOMPLETOS.
- Anexo corrompido ou inacessível: Retorne dados inacessiveis para o status.
- Multiplos anexos ou multiplas comandas: Admissão separada por colaborador, estruturação no retorno da LLM
- Queda de conexão no IMAP: Só validar processamento após a extração total do email (procedural ou AWAIT);
- Imagens de assinatura: Não lê

2. **Processamento da LLM:**
- Campos ausentes na comanda: Retorna no state dados incompletos.
- Divergencia na tipagem: Interpretação da LLM.
- Timeout ou API fora de serviço: retry com callback, cooldown por recall, só dispare o status quando a API estiver ok (AWAIT ou procedural), caso contrario permance o email na fila para processamento.
- Colaborador já no banco de dados: indiferente, tabela colaborador e admissao são entidades diferentes no fluxo.
- Resposta longa ou encadeamento de assunto: Ainda vou tratar isso.

3. **Interface:**
- Aprovação simultânea: Fila, o primeiro processa o segundo cancela se os eventos forem o mesmo, retorna erro.
Depois mexo nisso 

## 7. Fora do Escopo de Feature
1. **Recebimento de comanda por API**
2. **Não reprocessar emails já processados**