"""
data_manager.py - Módulo para geração e carregamento de dados
"""

import json
import os
from typing import List
from models import Sala, Laboratorio, Disciplina, TipoLaboratorio

class GeradorDados:
    """Classe responsável por gerar arquivos de dados de exemplo"""
    
    @staticmethod
    def _get_data_path(filename: str) -> str:
        """Retorna o caminho completo para o arquivo de dados"""
        # Obtém o diretório do script atual
        script_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(script_dir, filename)
    
    @staticmethod
    def gerar_salas(filename: str = "salas.json") -> None:
        """Gera arquivo JSON com dados de salas de exemplo"""
        filepath = GeradorDados._get_data_path(filename)
        
        salas = [
            {
                "id": "103",
                "capacidade_maxima": 10,
                "referencial": "Primeiro Andar"
            },
            {
                "id": "203",
                "capacidade_maxima": 25,
                "referencial": "Segundo Andar"
            },
            {
                "id": "204",
                "capacidade_maxima": 18,
                "referencial": "Segundo Andar"
            },
            {
                "id": "211",
                "capacidade_maxima": 33,
                "referencial": "Segundo Andar"
            },
            {
                "id": "212",
                "capacidade_maxima": 40,
                "referencial": "Segundo Andar"
            },
            {
                "id": "309",
                "capacidade_maxima": 27,
                "referencial": "Terceiro Andar"
            },
            {
                "id": "310",
                "capacidade_maxima": 48,
                "referencial": "Terceiro Andar"
            },
            {
                "id": "311",
                "capacidade_maxima": 45,
                "referencial": "Terceiro Andar"
            },
            {
                "id": "313",
                "capacidade_maxima": 50,
                "referencial": "Terceiro Andar"
            },
            {
                "id": "318",
                "capacidade_maxima": 28,
                "referencial": "Terceiro Andar"
            }
        ]
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(salas, f, indent=2, ensure_ascii=False)
        print(f"✅ Arquivo {filename} gerado com {len(salas)} salas em: {filepath}")
    
    @staticmethod
    def gerar_laboratorios(filename: str = "laboratorios.json") -> None:
        """Gera arquivo JSON com dados de laboratórios de exemplo"""
        filepath = GeradorDados._get_data_path(filename)
        
        laboratorios = [
            {
                "id": "105",
                "capacidade_maxima": 18,
                "tipo": "informatica",
                "referencial": "Primeiro Andar - Laboratório de Desenho"
            },
            {
                "id": "202",
                "capacidade_maxima": 12,
                "tipo": "hidraulica",
                "referencial": "Primeiro Andar - Laboratório de Hidráulica"
            },
            {
                "id": "208",
                "capacidade_maxima": 15,
                "tipo": "instalacoes_eletricas",
                "referencial": "Primeiro Andar - Laboratório de Instalações Elétricas"
            },
            {
                "id": "209",
                "capacidade_maxima": 15,
                "tipo": "maquinas_eletricas",
                "referencial": "Segundo Andar - Máquinas Elétricas"
            },
            {
                "id": "210",
                "capacidade_maxima": 15,
                "tipo": "acion",
                "referencial": "Segundo Andar - Laboratório de Acion"
            },
            {
                "id": "213",
                "capacidade_maxima": 15,
                "tipo": "mecanica",
                "referencial": "Segundo Andar - Laboratório de Mecânica"
            },
            {
                "id": "215",
                "capacidade_maxima": 14,
                "tipo": "metr",
                "referencial": "Segundo Andar - Laboratório de Metr."
            },
            {
                "id": "214",
                "capacidade_maxima": 25,
                "tipo": "informatica",
                "referencial": "Segundo Andar - Computadores"
            },
            {
                "id": "314",
                "capacidade_maxima": 15,
                "tipo": "eletronica",
                "referencial": "Terceiro Andar - Laboratório de Elétrica"
            },
            {
                "id": "315",
                "capacidade_maxima": 15,
                "tipo": "eletronica",
                "referencial": "Terceiro Andar - Laboratório de Elétrica"
            },
            {
                "id": "316",
                "capacidade_maxima": 15,
                "tipo": "clp",
                "referencial": "Terceiro Andar - Laboratório de CLP"
            },
            {
                "id": "317",
                "capacidade_maxima": 15,
                "tipo": "quimica",
                "referencial": "Terceiro Andar - Laboratório de Química"
            },
            {
                "id": "319C",
                "capacidade_maxima": 20,
                "tipo": "informatica",
                "referencial": "Terceiro Andar - Computadores"
            },
            {
                "id": "319D",
                "capacidade_maxima": 15,
                "tipo": "informatica",
                "referencial": "Terceiro Andar - Computadores"
            }
        ]
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(laboratorios, f, indent=2, ensure_ascii=False)
        print(f"✅ Arquivo {filename} gerado com {len(laboratorios)} laboratórios em: {filepath}")
    
    @staticmethod
    def gerar_disciplinas(filename: str = "disciplinas.json") -> None:
        """Gera arquivo JSON com dados de disciplinas de exemplo"""
        filepath = GeradorDados._get_data_path(filename)
                
        # Copia as disciplinas do documento fornecido (todas as 93 disciplinas)
        disciplinas = [
            {    
                "id": "INST_IND",    
                "nome": "Instr. Industrial",    
                "dias_semana": ["quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ENR_SOL_FOT",    
                "nome": "T.E. Energia Solar Fotovoltaca",    
                "dias_semana": ["quinta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "SEP",    
                "nome": "S.E.P.",    
                "dias_semana": ["quinta", "segunda"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "TR_REP_SS",    
                "nome": "Tr Rep Ss",    
                "dias_semana": ["segunda"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ELETROMAG",    
                "nome": "Eletromag",    
                "dias_semana": ["terca", "quinta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ELET_ANA",    
                "nome": "Eletrônica Analógica II",    
                "dias_semana": ["terca"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "INS_ELET",    
                "nome": "Instalações Elétricas",    
                "dias_semana": ["quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MED_ELET",    
                "nome": "Medidas Elétricas",    
                "dias_semana": ["sexta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "EQUA_DIF",    
                "nome": "Equações Diferentes",    
                "dias_semana": ["segunda", "terca", "quarta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MET_CIEN",    
                "nome": "Met. Científica",    
                "dias_semana": ["segunda"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "CIR_ELET",    
                "nome": "Circuitos Elétricos II",    
                "dias_semana": ["terca", "sexta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "INT_ECON",    
                "nome": "Introdução a Economia",    
                "dias_semana": ["terca"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "EQ_DIF_ORD",    
                "nome": "Equações Diferentes Ordinárias",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FUN_OFT",    
                "nome": "Fundamentos de O.F.T",    
                "dias_semana": ["quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "INT_ENG_SEG",    
                "nome": "Introdução a Engenharia Segura",    
                "dias_semana": ["quinta", "sexta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "CAL_FUN_VAR",    
                "nome": "Cálculo Funções Variáveis II",    
                "dias_semana": ["quinta", "sexta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "CIR_ELET_2",    
                "nome": "Circuitos Elétricos",    
                "dias_semana": ["segunda", "terca", "quinta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ELET_ANA_2",    
                "nome": "Eletrônica Analógica",    
                "dias_semana": ["segunda", "quarta", "sexta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "PROT_SIST",    
                "nome": "Prot Sistemas",    
                "dias_semana": ["terca", "quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MAQ_ELET",    
                "nome": "Máquinas Elétricas",    
                "dias_semana": ["terca"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "TDE",    
                "nome": "T.D.E.",    
                "dias_semana": ["quinta", "terca"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MAT_BAS",    
                "nome": "Matemática Básica",    
                "dias_semana": ["sexta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "CAL_FUN_VAR_REA",    
                "nome": "Cálculo Função 01 Variação Real",    
                "dias_semana": ["segunda", "terca", "quarta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 40    
            },    
            {    
                "id": "PROG_COM",    
                "nome": "Programa Completo I",    
                "dias_semana": ["segunda"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 40    
            },    
            {    
                "id": "CON_PROF_ENG",    
                "nome": "Contexto Prof Eng",    
                "dias_semana": ["terca"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 40    
            },    
            {    
                "id": "GAAV",    
                "nome": "G.A.A.V.",    
                "dias_semana": ["quarta", "sabado"],    
                "horarios": ["20:55-22:35", "10:40-12:20"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 40    
            },    
            {    
                "id": "INT_SOC",    
                "nome": "Intr Sociologia",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "PSI_APL",    
                "nome": "Psicologia Aplicada",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ELET_ANA_3",    
                "nome": "Eletrônica Analógica I",    
                "dias_semana": ["segunda", "quinta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FUND_HES_MAT",    
                "nome": "Fundamentos Hesit Materiais",    
                "dias_semana": ["terca"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FUND_ELETROM",    
                "nome": "Fundamentos Eletromagnéticos",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FUND_ECNO_MAT",    
                "nome": "Fundamentos I Ecno Mat",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FIC",    
                "nome": "F.I.C",    
                "dias_semana": ["segunda", "quarta", "quinta", "sexta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MAQ_TER_FLU",    
                "nome": "Máquinas Term Fluxo",    
                "dias_semana": ["segunda"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "GES_QUA",    
                "nome": "Gestão da Qualidade",    
                "dias_semana": ["segunda"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MAT_FIS_APLI",    
                "nome": "Matemática e Física Aplicadas",    
                "dias_semana": ["terca"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "GES_AMB",    
                "nome": "Gestão Ambiental",    
                "dias_semana": ["quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "TEC_MAT",    
                "nome": "Tecnologia Mat",    
                "dias_semana": ["quinta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ELET_ANA_POT",    
                "nome": "Elétrica Analógica Pot",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "INS_IND_ELEM_MAQ",    
                "nome": "Instr. Ind. Elem. Máquinas",    
                "dias_semana": ["sexta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "SIS_DIG",    
                "nome": "Sistemas Digitais",    
                "dias_semana": ["sexta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ELET_POT",    
                "nome": "Eletrônica de Potência I",    
                "dias_semana": ["segunda", "terca"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico":  "hidraulica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_INST_ELETR",    
                "nome": "Laboratório de Instalações Elétricas",    
                "dias_semana": ["segunda"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "instalacoes_eletricas",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_MQEL",    
                "nome": "Laboratório MqEl",    
                "dias_semana": ["segunda"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "maquinas_eletricas",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_MAQ_ELET",    
                "nome": "Laboratório Máquinas Elétricas II",    
                "dias_semana": ["terca"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "maquinas_eletricas",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_CONV_ENER",    
                "nome": "Laboratório Conv. Energia",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "maquinas_eletricas",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_ACIO",    
                "nome": "Laboratório Acion",    
                "dias_semana": ["terca", "quinta"],    
                "horarios": ["21:45-22:35", "19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "acion",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ACIO_ELET",    
                "nome": "Acion. Elétricos",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "acion",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "SIST_ELET_POT",    
                "nome": "Sistemas Elétricos Potência I",    
                "dias_semana": ["segunda", "sexta"],    
                "horarios": ["19:00-20:40", "19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "metr",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "CONT_PROC",    
                "nome": "Controle de Processos",    
                "dias_semana": ["terca", "quinta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "metr",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MAQ_ELET_2",    
                "nome": "Máquinas Elétricas II",    
                "dias_semana": ["terca", "quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "metr",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_SIST_ANA",    
                "nome": "Laboratório Elétrica analógica I",    
                "dias_semana": ["segunda"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "eletronica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_ELET_DG",    
                "nome": "Laboratório Eletrônico Dg",    
                "dias_semana": ["terca"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "eletronica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_CIRC_EL",    
                "nome": "Laboratório Circuito Elétricos",    
                "dias_semana": ["terca"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "eletronica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_ELETR",    
                "nome": "Laboratório Eletrt",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40", "20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "eletronica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "AUT_IND",    
                "nome": "Auto Industrial",    
                "dias_semana": ["segunda"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "clp",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_INST_IND",    
                "nome": "Laboratório Instalações Industrial",    
                "dias_semana": ["quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "clp",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "CONT_HID_PNE",    
                "nome": "Controle Hidrico Pne",    
                "dias_semana": ["terca"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "informatica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "DES_AX_COM",    
                "nome": "Des Ax Com",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40", "19:00-20:40", "20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "informatica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ROB",    
                "nome": "Robótica",    
                "dias_semana": ["quarta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "informatica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_ELETROMAG",    
                "nome": "Laboratório Eletromagnético",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "informatica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MET_NUM",    
                "nome": "Mét Numer",    
                "dias_semana": ["segunda", "quinta"],    
                "horarios": ["19:00-20:40", "19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "informatica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "MET_PES",    
                "nome": "Metodologia da Pesquisa",    
                "dias_semana": ["quarta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "informatica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "ANA_SIST_LIN",    
                "nome": "Análise Sistemas Lineares",    
                "dias_semana": ["sabado"],    
                "horarios": ["10:40-12:20"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FIL_TEC",    
                "nome": "Filosofia da Tecnologia",    
                "dias_semana": ["sabado"],    
                "horarios": ["10:40-12:20"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FUND_OFT",    
                "nome": "Fundamentos de O.F.T.",    
                "dias_semana": ["sabado"],    
                "horarios": ["08:40-10:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "TCCL",    
                "nome": "T.C.C.L",    
                "dias_semana": ["sabado"],    
                "horarios": ["10:40-11:30"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "EST_SUP",    
                "nome": "Estágio Supervisionado",    
                "dias_semana": ["sabado"],    
                "horarios": ["14:00-15:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 20    
            },    
            {    
                "id": "QUIM",    
                "nome": "Química",    
                "dias_semana": ["sabado"],    
                "horarios": ["08:40-10:40"],    
                "eh_teorica": True,    
                "laboratorio_especifico": None,    
                "quantidade_alunos": 40    
            },    
            {    
                "id": "LAB_CONT_COM_ELET",    
                "nome": "Laboratório Contr Com Elétr",    
                "dias_semana": ["sabado"],    
                "horarios": ["08:40-10:40"],    
                "eh_teorica": True,     
                "laboratorio_especifico":None,     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "SIST_COM",    
                "nome": "Sistema de Comunicacoes",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "hidraulica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_INST_ELET_2",
                "nome": "Laboratório Instalações Eletrônicas",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "instalacoes_eletricas",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FIS_EXP_1",    
                "nome": "Física Experimental II",    
                "dias_semana": ["sexta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "acion",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_MED",    
                "nome": "Laboratório Medidas",    
                "dias_semana": ["sabado"],    
                "horarios": ["08:40-10:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico":"acion",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "FIS_EXP_2",    
                "nome": "Física Experimental I (M.O.F.T)",    
                "dias_semana": ["sabado"],    
                "horarios": ["10:40-12:20"],    
                "eh_teorica": False,     
                "laboratorio_especifico":"acion",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_ELET_ANA_1",    
                "nome": "Laboratório Elétrico Analógico II",    
                "dias_semana": ["quinta"],    
                "horarios": ["19:00-20:40"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "eletronica",     
                "quantidade_alunos": 20    
            },    
            {    
                "id": "LAB_CIRC_ELET",    
                "nome": "Laboratório Circuitos Elétricos I",    
                "dias_semana": ["quinta"],    
                "horarios": ["20:55-22:35"],    
                "eh_teorica": False,     
                "laboratorio_especifico": "eletronica", 
                "quantidade_alunos": 20
            },
            {
                "id": "LAB_ELET_ANA_2",
                "nome": "Laboratório Elétrico Analógico",
                "dias_semana": ["sexta"],
                "horarios": ["19:00-20:40", "20:55-22:35"],
                "eh_teorica": False, 
                "laboratorio_especifico": "eletronica", 
                "quantidade_alunos": 20
            },
            {
                "id": "LAB_CONT_PRO",
                "nome": "Laboratório Controle Processos",
                "dias_semana": ["quinta"],
                "horarios": ["19:00-20:40"],
                "eh_teorica": False, 
                "laboratorio_especifico": "clp", 
                "quantidade_alunos": 20
            },
            {
                "id": "CONT_COM",
                "nome": "T.E Controle Com",
                "dias_semana": ["sexta"],
                "horarios": ["19:00-20:40"],
                "eh_teorica": False, 
                "laboratorio_especifico": "clp", 
                "quantidade_alunos": 20
            },
            {
                "id": "LAB_AUT_IND",
                "nome": "Laboratório Aut Industrial",
                "dias_semana": ["sexta"],
                "horarios": ["20:55-22:35"],
                "eh_teorica": False, 
                "laboratorio_especifico": "clp", 
                "quantidade_alunos": 20
            },
            {
                "id": "LAB_QUIM",
                "nome": "Laboratório de Quimica",
                "dias_semana": ["sexta"],
                "horarios": ["19:00-20:40", "20:55-22:35"],
                "eh_teorica": False, 
                "laboratorio_especifico": "quimica", 
                "quantidade_alunos": 40
            },
            {
                "id": "DTC",
                "nome": "D.T.C",
                "dias_semana": ["quinta", "sexta"],
                "horarios": ["19:00-20:40", "20:55-22:35"],
                "eh_teorica": False, 
                "laboratorio_especifico": "informatica", 
                "quantidade_alunos": 40
            },
            {
                "id": "ANA_PRO_ORI",
                "nome": "Análise Programa Orient",
                "dias_semana": ["quinta"],
                "horarios": ["20:55-22:35"],
                "eh_teorica": False, 
                "laboratorio_especifico": "informatica", 
                "quantidade_alunos": 20
            },
            {
                "id": "LAB_PRG",
                "nome": "Laboratório Prg I",
                "dias_semana": ["quinta"],
                "horarios": ["19:00-20:40", "20:55-22:35"],
                "eh_teorica": False, 
                "laboratorio_especifico": "informatica", 
                "quantidade_alunos": 40
            },
            {
                "id": "LAB_INF",
                "nome": "Laboratório de Informática",
                "dias_semana": ["sexta"],
                "horarios": ["19:00-20:40"],
                "eh_teorica": False, 
                "laboratorio_especifico": "informatica", 
                "quantidade_alunos": 20
            },
            {
                "id": "INST_ELET_2",
                "nome": "Instalações Elétricas",
                "dias_semana": ["segunda", "quarta"],
                "horarios": ["19:00-19:50", "19:50-20:40"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "MEC_TER_RESIS_MAT",
                "nome": "Mec.Term.Resist.Mat",
                "dias_semana": ["quinta"],
                "horarios": ["19:00-19:50", "19:50-20:40"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "PROG_APLC_MICR",
                "nome": "Programação Aplicada pra Micr.",
                "dias_semana": ["quinta"],
                "horarios": ["19:00-19:50", "19:50-20:40"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "MET_MANT_SOLD",
                "nome": "Met. Mant. Soldagem",
                "dias_semana": ["quinta"],
                "horarios": ["20:55-21:45", "21:45-22:35"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "PROC_USI",
                "nome": "Proc. Usigagem",
                "dias_semana": ["sexta"],
                "horarios": ["20:55-21:45", "21:45-22:35"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "ANALI_SIS_LINE",
                "nome": "Analise de Sistemas Lineares",
                "dias_semana": ["segunda", "sabado"],
                "horarios": ["20:55-22:35", "10:40-12:20"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "CONV_ENERG",
                "nome": "Conversão de Energia",
                "dias_semana": ["segunda", "terca"],
                "horarios": ["19:00-20:40", "19:00-20:40"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "INST_INDUS",
                "nome": "Instrumentação Industrial",
                "dias_semana": ["terca", "quarta"],
                "horarios": ["20:55-21:45", "21:45-22:35"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "ESTAT",
                "nome": "Estatística",
                "dias_semana": ["quarta", "sexta"],
                "horarios": ["19:00-20:40", "20:55-22:35"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "S.E.P_2",
                "nome": "S.E.P",
                "dias_semana": ["quarta"],
                "horarios": ["19:00-19:50", "19:50-20:40"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "FENO_TRANS",
                "nome": "Fênomenos de Transporte",
                "dias_semana": ["quinta"],
                "horarios": ["20:55-21:45", "21:45-22:35"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "MAQ_ELET_3",
                "nome": "Máquinas Elétricas",
                "dias_semana": ["segunda", "terca"],
                "horarios": ["20:55-22:35", "19:00-20:40"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            },
            {
                "id": "LAB_PLC",
                "nome": "Lab PCL",
                "dias_semana": ["terca"],
                "horarios": ["20:55-21:45"],
                "eh_teorica": True,
                "laboratorio_especifico": None,
                "quantidade_alunos": 20
            }
        ]
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(disciplinas, f, indent=2, ensure_ascii=False)
        print(f"✅ Arquivo {filename} gerado com {len(disciplinas)} disciplinas em: {filepath}")
    
    @classmethod
    def gerar_todos_arquivos(cls) -> None:
        """Gera todos os arquivos de dados de uma vez"""
        print("🔄 Gerando arquivos de dados...")
        cls.gerar_salas()
        cls.gerar_laboratorios()
        cls.gerar_disciplinas()
        print("✅ Todos os arquivos foram gerados com sucesso!\n")

class CarregadorDados:
    """Classe responsável por carregar dados dos arquivos JSON"""
    
    @staticmethod
    def _get_data_path(filename: str) -> str:
        """Retorna o caminho completo para o arquivo de dados"""
        # Obtém o diretório do script atual
        script_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(script_dir, filename)
    
    @staticmethod
    def carregar_salas(filename: str = "salas.json") -> List[Sala]:
        """Carrega dados de salas do arquivo JSON"""
        filepath = CarregadorDados._get_data_path(filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            
            salas = [Sala(**item) for item in dados]
            print(f"📋 Carregadas {len(salas)} salas de: {filepath}")
            return salas
            
        except FileNotFoundError:
            raise FileNotFoundError(f"Arquivo {filepath} não encontrado. Execute --gerar-dados primeiro.")
        except json.JSONDecodeError as e:
            raise ValueError(f"Erro ao decodificar JSON em {filepath}: {e}")
        except Exception as e:
            raise Exception(f"Erro ao carregar salas: {e}")
    
    @staticmethod
    def carregar_laboratorios(filename: str = "laboratorios.json") -> List[Laboratorio]:
        """Carrega dados de laboratórios do arquivo JSON"""
        filepath = CarregadorDados._get_data_path(filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            
            laboratorios = []
            for item in dados:
                try:
                    lab = Laboratorio(
                        id=item["id"],
                        capacidade_maxima=item["capacidade_maxima"],
                        tipo=TipoLaboratorio(item["tipo"]),
                        referencial=item["referencial"]
                    )
                    laboratorios.append(lab)
                except ValueError as e:
                    print(f"⚠️  Ignorando laboratório {item.get('id', 'DESCONHECIDO')}: tipo inválido '{item.get('tipo')}'")
                    continue
            
            print(f"🔬 Carregados {len(laboratorios)} laboratórios de: {filepath}")
            return laboratorios
            
        except FileNotFoundError:
            raise FileNotFoundError(f"Arquivo {filepath} não encontrado. Execute --gerar-dados primeiro.")
        except json.JSONDecodeError as e:
            raise ValueError(f"Erro ao decodificar JSON em {filepath}: {e}")
        except Exception as e:
            raise Exception(f"Erro ao carregar laboratórios: {e}")
    
    @staticmethod
    def carregar_disciplinas(filename: str = "disciplinas.json") -> List[Disciplina]:
        """Carrega dados de disciplinas do arquivo JSON"""
        filepath = CarregadorDados._get_data_path(filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            
            disciplinas = []
            for item in dados:
                try:
                    lab_tipo = None
                    if item["laboratorio_especifico"]:
                        lab_tipo = TipoLaboratorio(item["laboratorio_especifico"])
                    
                    disciplina = Disciplina(
                        id=item["id"],
                        nome=item["nome"],
                        dias_semana=item["dias_semana"],
                        horarios=item["horarios"],
                        eh_teorica=item["eh_teorica"],
                        laboratorio_especifico=lab_tipo,
                        quantidade_alunos=item["quantidade_alunos"]
                    )
                    disciplinas.append(disciplina)
                    
                except ValueError as e:
                    print(f"⚠️  Ignorando disciplina {item.get('id', 'DESCONHECIDA')}: {e}")
                    continue
            
            print(f"📚 Carregadas {len(disciplinas)} disciplinas de: {filepath}")
            return disciplinas
            
        except FileNotFoundError:
            raise FileNotFoundError(f"Arquivo {filepath} não encontrado. Execute --gerar-dados primeiro.")
        except json.JSONDecodeError as e:
            raise ValueError(f"Erro ao decodificar JSON em {filepath}: {e}")
        except Exception as e:
            raise Exception(f"Erro ao carregar disciplinas: {e}")
    
    @classmethod
    def carregar_todos_dados(cls) -> tuple[List[Sala], List[Laboratorio], List[Disciplina]]:
        """Carrega todos os dados de uma vez"""
        print("📥 Carregando dados dos arquivos...")
        salas = cls.carregar_salas()
        laboratorios = cls.carregar_laboratorios()
        disciplinas = cls.carregar_disciplinas()
        print("✅ Todos os dados foram carregados com sucesso!\n")
        return salas, laboratorios, disciplinas

def validar_dados(salas: List[Sala], laboratorios: List[Laboratorio], disciplinas: List[Disciplina]) -> bool:
    """Valida a consistência dos dados carregados"""
    print("🔍 Validando dados...")
    
    problemas = []
    
    # Verifica se há IDs duplicados
    ids_salas = [s.id for s in salas]
    if len(ids_salas) != len(set(ids_salas)):
        problemas.append("IDs de salas duplicados encontrados")
    
    ids_labs = [l.id for l in laboratorios]
    if len(ids_labs) != len(set(ids_labs)):
        problemas.append("IDs de laboratórios duplicados encontrados")
    
    ids_disc = [d.id for d in disciplinas]
    if len(ids_disc) != len(set(ids_disc)):
        problemas.append("IDs de disciplinas duplicados encontrados")
    
    # Verifica disciplinas que requerem laboratórios específicos
    tipos_labs_disponiveis = set(lab.tipo for lab in laboratorios)
    for disc in disciplinas:
        if disc.requer_laboratorio_especifico():
            if disc.laboratorio_especifico not in tipos_labs_disponiveis:
                problemas.append(f"Disciplina '{disc.nome}' requer laboratório '{disc.laboratorio_especifico.value}' que não está disponível")
    
    # Verifica capacidades
    for disc in disciplinas:
        if disc.eh_teorica:
            salas_adequadas = [s for s in salas if s.capacidade_maxima >= disc.quantidade_alunos]
            if not salas_adequadas:
                problemas.append(f"Disciplina teórica '{disc.nome}' com {disc.quantidade_alunos} alunos não tem salas adequadas")
        else:
            labs_adequados = [l for l in laboratorios 
                            if l.capacidade_maxima >= disc.quantidade_alunos 
                            and (disc.laboratorio_especifico is None or l.tipo == disc.laboratorio_especifico)]
            if not labs_adequados:
                problemas.append(f"Disciplina prática '{disc.nome}' com {disc.quantidade_alunos} alunos não tem laboratórios adequados")
    
    if problemas:
        print("❌ Problemas encontrados nos dados:")
        for problema in problemas:
            print(f"   • {problema}")
        return False
    else:
        print("✅ Todos os dados são válidos!")
        return True
