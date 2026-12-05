from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any


@dataclass(kw_only=True)
class Colaborador:
    nome: str
    cpf: str
    data_nascimento: date
    local_atuacao: str
    contato_email: str
    contato_numero: str
    criado_em: datetime
    atualizado_em: datetime
    id: int | None = None


@dataclass(kw_only=True)
class FilaProcessamentoEmail:
    email_message_id: str
    email_remetente: str
    email_assunto: str
    email_recebido_em: datetime
    tipo_solicitacao: str
    status_processamento: str
    criado_em: datetime
    atualizado_em: datetime
    id: int | None = None
    admissao_id: int | None = None
    prioridade: int = 0
    tentativas: int = 0
    max_tentativas: int = 3
    ultimo_erro: str | None = None
    proxima_tentativa_em: datetime | None = None
    processamento_iniciado_em: datetime | None = None
    processamento_finalizado_em: datetime | None = None


@dataclass(kw_only=True)
class AnexoEmail:
    email_id: int
    nome_arquivo: str
    mime_type: str
    tamanho_bytes: int
    storage_key: str
    hash_sha256: str
    status_extracao: str
    metodo_extracao: str
    criado_em: datetime
    atualizado_em: datetime
    id: int | None = None
    conteudo_extraido: Any | None = None
    ultimo_erro: str | None = None


@dataclass(kw_only=True)
class Admissao:
    colaborador_id: int
    projeto_id: int
    cargo: str
    salario: Decimal
    valor_va: Decimal
    carga_horaria: str
    fonte_pagadora: str
    fonte_pagadora_id: int
    cnpj: str
    estado: str
    tipo_contrato: str
    local_trabalho: str
    data_admissao: date
    status_atual: str
    criado_em: datetime
    atualizado_em: datetime
    id: int | None = None


@dataclass(kw_only=True)
class FormularioAdmissao:
    admissao_id: int
    nome_completo: str
    nome_social: str
    data_nascimento: date
    sexo: str
    estado_civil: str
    naturalidade_cidade: str
    naturalidade_uf: str
    nacionalidade: str
    grau_instrucao: str
    nome_mae: str
    nome_pai: str
    cpf_alfanumerico: str
    rg_orgao_emissor: str
    rg_uf: str
    rg_num: str
    rg_data_emissao: date
    pis_pasep_nit: str
    titulo_eleitor: str
    titulo_eleitor_zona: str
    titulo_eleitor_secao: str
    ctps: str
    ctps_num: str
    ctps_serie: str
    ctps_uf: str
    certificado_reservista: str
    cnh_numero: str
    cnh_categoria: str
    cnh_validade: date
    email_pessoal: str
    numero_pessoal: str
    telefone_recado: str
    cep_alfanumerico: str
    logradouro: str
    numero_logradouro: str
    complemento_logradouro: str
    bairro_logradouro: str
    cidade_logradouro: str
    uf_logradouro: str
    banco_instituicao: str
    banco_agencia: str
    numero_conta: str
    tipo_conta: str
    chave_pix: str
    optante_vt: bool
    criado_em: datetime
    id: int | None = None


@dataclass(kw_only=True)
class ValeTransporte:
    admissao_id: int
    vt_valor_diario: Decimal
    vt_trechos: Any
    vt_numero_riocard: str
    criado_em: datetime


@dataclass(kw_only=True)
class Documento:
    admissao_id: int
    tipo_documento: str
    storage_key: str
    nome_arquivo: str
    mime_type: str
    tamanho_bytes: int
    status_validacao: str
    resultado_validacao_ia: Any
    versao: int
    hash_sha256: str
    motivo_reprovacao: str
    criado_em: datetime
    atualizado_em: datetime
    validado_em: datetime
    id: int | None = None
    validado_por: int | None = None


@dataclass(kw_only=True)
class Projeto:
    projeto_codigo: int
    projeto_nome: str
    projeto_limite_vt: Decimal
    projeto_limite_va: Decimal
    projeto_plano_saude: bool
    projeto_seguro_vida: bool
    projeto_status: str
    cnpj: str
    criado_em: datetime
    atualizado_em: datetime
    id: int | None = None


@dataclass(kw_only=True)
class Dependente:
    formulario_id: int
    nome: str
    cpf: str
    parentesco: str
    data_nascimento: date
    dependente_ir: bool
    salario_familia: bool
    id: int | None = None
