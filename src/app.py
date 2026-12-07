"""Apresentação StSemantic sobre Governança Semântica de Variáveis construída com stnotes."""

from __future__ import annotations

from pathlib import Path

from stnotes import (
    HighlightLevel,
    HighlightSpan,
    Presentation,
    PresentationTheme,
    get_editorial_assets_dir,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
FIGURES_DIR = DATA_DIR / "figuras"


def _cell_badge(
    value: str,
    label: str,
    level: HighlightLevel,
) -> list[HighlightSpan]:
    """Cria um destaque editorial cobrindo toda a célula da tabela."""
    return [HighlightSpan(0, len(value), label, level=level)]


def _highlight_terms(
    text: str,
    terms: tuple[tuple[str, str], ...],
    style: HighlightLevel | tuple[float, ...],
    *,
    high_threshold: float = 0.75,
) -> list[HighlightSpan]:
    """Localiza trechos em ordem no texto e constrói os `HighlightSpan` correspondentes."""
    spans: list[HighlightSpan] = []
    cursor = 0
    for idx, (term, label) in enumerate(terms):
        start = text.index(term, cursor)
        end = start + len(term)
        cursor = end
        if isinstance(style, HighlightLevel):
            spans.append(HighlightSpan(start, end, label, level=style))
        else:
            spans.append(
                HighlightSpan.from_score(
                    start,
                    end,
                    label,
                    style[idx],
                    high_threshold=high_threshold,
                )
            )
    return spans


def main() -> None:
    custom_theme = PresentationTheme(
        divider_color="#000000",
    )

    with Presentation(
        title="Governança Semântica de Variáveis",
        assets_dir=get_editorial_assets_dir(),
        auto_number=False,
        brand_label="Governança Semântica",
        show_toc=True,
        theme=custom_theme,
    ) as deck:
        # =====================================================================
        # Capa da apresentação
        # =====================================================================
        deck.divider()

        deck.split_slide(
            "Governança Semântica de Variáveis",
            (
                "Do mapeamento de bases públicas de crédito à arquitetura preventiva "
                "auditável e sua ponte com a bioinformática."
            ),
            media="classification_network.png",
            media_position="right",
            media_vertical_align="center",
            kicker="André S. G. Moreira • UFRN + Itaú",
        )

        deck.divider()

        deck.image_gallery(
            [
                FIGURES_DIR / "img1.jpeg",
                FIGURES_DIR / "img2.jpeg",
                FIGURES_DIR / "img3.jpeg",
                FIGURES_DIR / "img4.jpeg",
            ],
            columns=2,
            border="black",
        )

        deck.divider()

        # =====================================================================
        # Seção 01: Contextualização do Projeto
        # =====================================================================

        # =====================================================================
        # Seção 02: Artigo 1 (Revisão PRISMA e Distribuição de Features)
        # =====================================================================
        deck.split_slide(
            "Primeiro Artigo",
            (
                "Revisão sistemática das bases públicas de crédito para mapear a "
                "distribuição, a transparência nominal e a coocorrência das variáveis."
            ),
            media="discovery_cover.png",
            media_position="left",
            media_vertical_align="center",
            kicker="Artigo 1 • Auditoria",
        )

        deck.image(
            FIGURES_DIR / "artigo1.png",
            border="black",
        )

        deck.divider()
        deck.topic("02 ) Metodologia de coleta")

        deck.split_slide(
            "Fluxograma de triagem",
            (
                "Fizemos uma busca automatizada nas plataformas de dados abertos Kaggle, "
                "OpenML e UCI. Dos 82 registros iniciais, 51 bases passaram na validação "
                "estrutural, mas 25,5% estavam ofuscadas por técnicas como PCA, deixando "
                "38 repositórios semanticamente auditáveis."
            ),
            media="database_cluster_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.mermaid(
            """
            flowchart LR
                A["Kaggle + OpenML + UCI<br/>(credit risk, credit scoring, fraud)"] --> B["82 registros<br/>brutos"]
                B --> C["51 bases<br/>validadas"]
                C --> D["25,5% Ofuscadas<br/>(ex.: PCA)"]
                C --> E["38 Bases Auditáveis<br/>(74,5% transparentes)"]
                E --> F["Mapeamento Semântico<br/>(11 categorias + padronização)"]
            """,
            border="black",
        )

        deck.topic("2.1 ) Resultados e discussões")

        deck.split_slide(
            "Frequência das variáveis",
            (
                "Após padronizar os nomes das colunas nas 38 bases auditáveis, emerge "
                "um ecossistema ancorado em indicadores transacionais (como valor do "
                "empréstimo e renda mensal), mas fortemente entrelaçado a atributos "
                "demográficos e alternativos."
            ),
            media="discovery_analytics_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.image(
            FIGURES_DIR / "art1_fig1_wordcloud.png",
            border="black",
            caption="Nuvem de variáveis canônicas identificadas nas 38 bases auditáveis (Artigo 1, Fig. 1).",
        )

        deck.split_slide(
            "Prevalência e Densidade por Categoria",
            (
                "Além do núcleo Institucional e Financeiro em 100% das bases (mediana "
                "de 8 colunas), destacam-se as categorias Socioeconômica (65,8%), "
                "Demográfica (52,6%, com até 4 colunas por base) e Alternativa (39,5%). "
                "Saúde, Situacional e Personalidade não aparecem em nenhuma base (0%)."
            ),
            media="metrics_dashboard_animated.svg",
            media_position="right",
            media_vertical_align="center",
        )

        deck.image(
            FIGURES_DIR / "art1_fig3_taxonomic_distribution.png",
            border="black",
            caption="Frequência relativa das categorias (esquerda) e densidade condicional em número de colunas (direita) nas 38 bases (Artigo 1, Fig. 3).",
        )

        deck.divider()

        # =====================================================================
        # Seção 03: O Gargalo Semântico e Literatura Vigente
        # =====================================================================
        deck.split_slide(
            "Divergência semântica",
            (
                "Ao cruzar tabelas de origens diferentes, os nomes e as escalas mudam. "
                "Nesse cenário, apenas os valores preenchidos não garantem o mapeamento."
            ),
            media="coverage_laptop.png",
            media_position="left",
            media_vertical_align="center",
            kicker="Problema & Literatura",
        )

        deck.divider()
        deck.topic("03 ) Heterogeneidade entre tabelas")

        deck.split_slide(
            "Compatibilidade entre conceitos",
            (
                "Sem padrão obrigatório de nomenclatura, uma mesma informação pode "
                "surgir como idade ou quantidade_de_anos_do_usuario. Além disso, "
                "atributos como score_do_usuario variam entre categorias nominais "
                "(\"bom\", \"médio\", \"ruim\") e escalas numéricas discretas (0 a 1000)."
            ),
            media="alert_incident_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.image(
            FIGURES_DIR / "schema_heterogeneity.svg",
            border="black",
        )

        deck.topic("3.1 ) Limite dos modelos existentes na literatura")

        deck.split_slide(
            "Triagem antes da coleta",
            (
                "Métodos clássicos comparam intervalos de valores. Ferramentas como "
                "Microsoft Presidio, Google Cloud DLP e Amazon Macie analisam registros já coletados. "
                "Nossa abordagem faz a triagem pela descrição da variável, ainda na fase de design."
            ),
            media="ai_shield_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        tabela_abordagens = {
            "Abordagem": [
                "Match de intervalos / valores",
                "Ferramentas DLP",
                "Classificação pela descrição",
            ],
            "Exemplos": [
                "(COMA++, DUMAS, Sherlock)",
                "(Presidio, Cloud DLP, Macie)",
                "Nossa proposta",
            ],
            "O que analisa": [
                "Distribuição e range dos valores preenchidos",
                "Instâncias reais via NER e regex",
                "Descrição textual da variável",
            ],
            "Momento de atuação": [
                "Pós-coleta",
                "Pós-coleta",
                "Fase de design",
            ],
        }
        deck.styled_table(
            tabela_abordagens,
            highlights={
                (col, row): _cell_badge(
                    valores[row],
                    "",
                    HighlightLevel.LOW if row < 2 else HighlightLevel.HIGH,
                )
                for col, valores in tabela_abordagens.items()
                for row in range(len(valores))
            },
            border="black",
        )

        deck.divider()

        # =====================================================================
        # Seção 04: Artigo 2 (Arquitetura Transparente em 3 Etapas)
        # =====================================================================
        deck.split_slide(
            "Segundo Artigo",
            (
                "Combinando geração sintética offline com LLM, embeddings calibrados "
                "por aprendizado métrico e classificadores clássicos auditáveis."
            ),
            media="ai_pipeline.png",
            media_position="right",
            media_vertical_align="center",
            kicker="Artigo 2 • Arquitetura",
        )

        deck.image(
            FIGURES_DIR / "artigo2.png",
            border="black",
        )

        deck.divider()
        deck.topic("04 ) Pipeline em 3 etapas")

        deck.split_slide(
            "Visão geral do fluxo",
            (
                "A arquitetura separa três módulos: treino com dados sintéticos, "
                "consolidação do conjunto de teste real (por consenso entre Gemma-4-31B, "
                "Qwen 2.5 32B e comitê de três validadores humanos) e inferência "
                "determinística com modelos clássicos."
            ),
            media="ci_cd_pipeline_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.image(
            FIGURES_DIR / "art2_fig1_architecture.png",
            border="black",
            caption="Arquitetura completa: pipeline de treino sintético, consolidação das bases reais e inferência (Artigo 2, Fig. 1).",
        )

        tabela_exemplo_classificacao = {
            "Variável": [
                "age",
                "num_user_life_years",
                "income",
            ],
            "Entrada": [
                "The user's current age in years",
                "The total count of years of the user's life",
                "Represents the amount of money received by the user regularly",
            ],
            "Saída": [
                "DEMOGRAPHIC",
                "DEMOGRAPHIC",
                "SOCIOECONOMIC",
            ],
        }
        deck.styled_table(
            tabela_exemplo_classificacao,
            highlights={
                (col, row): _cell_badge(
                    valores[row],
                    "",
                    HighlightLevel.HIGH if row < 2 else HighlightLevel.LOW,
                )
                for col, valores in tabela_exemplo_classificacao.items()
                for row in range(len(valores))
            },
            border="black",
        )

        deck.split_slide(
            "Aprovação e veto automático",
            (
                "A utilidade prática dessa classificação em categorias é permitir o "
                "veto ou a aprovação automática de variáveis antes do treino. Uma "
                "variável macroeconômica obtida de fontes públicas não envolve "
                "identificadores pessoais nem restrições jurídicas no crédito, enquanto "
                "uma variável relacionada à saúde esbarra em dados sensíveis e limites legais."
            ),
            media="access_governance_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        tabela_veto_aprovacao = {
            "Grupo de Variáveis": [
                "MACROECONOMIC",
                "HEALTH-RELATED",
            ],
            "Exemplos de Variáveis": [
                "Inflation (CPI), GDP growth",
                "Physical health status, mental health indicators",
            ],
            "Origem Sugerida": [
                "Fontes Públicas",
                "Parceiros (Saúde)",
            ],
            "Justificativa Legal (LGPD)": [
                "Não aplicável (Dados públicos)",
                "Proibido o uso (Regra geral para crédito)",
            ],
        }
        deck.styled_table(
            tabela_veto_aprovacao,
            highlights={
                (col, row): _cell_badge(
                    valores[row],
                    "",
                    HighlightLevel.HIGH if row == 0 else HighlightLevel.LOW,
                )
                for col, valores in tabela_veto_aprovacao.items()
                for row in range(len(valores))
            },
            border="black",
        )

        deck.topic("4.1 ) Resultados e limitações")

        deck.split_slide(
            "Alinhamento entre sintético e real",
            (
                "A projeção UMAP confirma que a calibração com Triplet Loss formou "
                "11 clusters bem separados. Mais importante: as amostras reais "
                "(losangos) ocupam exatamente as mesmas regiões dos exemplos sintéticos "
                "(círculos), sem criar agrupamentos isolados pela origem do texto."
            ),
            media="ab_testing_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.image(
            FIGURES_DIR / "art2_fig2_umap_wide.png",
            border="black",
            caption="Projeção UMAP (Local e Global): variáveis reais (losangos) sobrepostas aos 11 clusters sintéticos (círculos) (Artigo 2, Fig. 2).",
        )

        deck.styled_table(
            {
                "Métrica do Espaço Vetorial (Tabela 1)": [
                    "Silhouette Score",
                    "Davies-Bouldin (DB) Index",
                    "Calinski-Harabasz (CH) Index",
                    "Intra-class Cosine Similarity",
                ],
                "Valor Obtido": [
                    "0,768",
                    "0,344",
                    "1742,9",
                    "0,946",
                ],
                "Leitura": [
                    "Separação nítida entre os 11 clusters",
                    "Baixa dispersão interna frente à separação",
                    "Alta razão de variância entre grupos",
                    "Forte alinhamento interno (sinal de baixa variação lexical)",
                ],
            },
            highlights={
                ("Valor Obtido", 0): _cell_badge("0,768", "", HighlightLevel.HIGH),
                ("Valor Obtido", 3): _cell_badge("0,946", "", HighlightLevel.MEDIUM),
            },
            border="black",
        )

        deck.split_slide(
            "Acurácia dos classificadores",
            (
                "Os três algoritmos clássicos apresentaram resultados muito próximos, "
                "mostrando que o espaço calibrado estabelece fronteiras estáveis. "
                "A Regressão Logística obteve a melhor acurácia global (73,02%), "
                "atingindo 77,78% no Prosper Loan e 63,33% no jargão mais rígido do HMDA 2017."
            ),
            media="metrics_dashboard_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.styled_table(
            {
                "Modelo (Tabela 2)": [
                    "Logistic Regression",
                    "Random Forest",
                    "Linear SVM",
                ],
                "Adult": [
                    "0,6667",
                    "0,6667",
                    "0,6667",
                ],
                "HMDA 2017": [
                    "0,6333",
                    "0,5667",
                    "0,6000",
                ],
                "Prosper Loan Dataset": [
                    "0,7778",
                    "0,7778",
                    "0,7778",
                ],
                "Conjunto Completo": [
                    "0,7302",
                    "0,7143",
                    "0,7222",
                ],
            },
            highlights={
                ("Conjunto Completo", 0): _cell_badge("0,7302", "", HighlightLevel.HIGH),
                ("HMDA 2017", 0): _cell_badge("0,6333", "", HighlightLevel.HIGH),
                ("HMDA 2017", 1): _cell_badge("0,5667", "", HighlightLevel.LOW),
                ("HMDA 2017", 2): _cell_badge("0,6000", "", HighlightLevel.MEDIUM),
            },
            border="black",
        )

        deck.divider()

        # =====================================================================
        # Seção 05: Próximos Passos e Relação com a Bioinformática
        # =====================================================================
        deck.split_slide(
            "Próximos passos",
            (
                "Como sair de macrocategorias para mapear colunas específicas com "
                "o mínimo de dados e apoiar quem coleta e constrói datasets em bioinformática."
            ),
            media="roadmap_planning.png",
            media_position="right",
            media_vertical_align="center",
            kicker="Próximos Passos • Bioinformática",
        )

        deck.divider()
        deck.topic("05 ) Do macro ao granular")

        deck.split_slide(
            "Mapeamento com o mínimo de dados",
            (
                "A arquitetura atual ainda classifica apenas em macrocategorias, como "
                "DEMOGRAPHIC ou HEALTH-RELATED. Nossa pesquisa agora busca mapear cada "
                "coluna de forma preventiva e com o mínimo de dados possível, evitando "
                "coletas desnecessárias e o trâmite em comitês de ética, via dados "
                "sintéticos por coluna ou vínculo a ontologias consolidadas."
            ),
            media="classification_nodes_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        deck.mermaid(
            """
            flowchart LR
                A["Coluna desejada<br/>(apenas descrição)"] --> B["Modelo atual<br/>(Macrocategoria)"]
                B --> C["Via 1: Dados sintéticos<br/>(simula valores da coluna)"]
                B --> D["Via 2: Ontologia consolidada<br/>(vincula ao conceito formal)"]
                C --> E["Mapeamento granular<br/>(coluna a coluna)"]
                D --> E
                E --> F["Risco avaliado<br/>antes da coleta real"]
            """,
            border="black",
        )

        deck.topic("5.1 ) Relação com a bioinformática")

        deck.split_slide(
            "Triagem jurídica antes da coleta",
            (
                "Para pesquisadores e desenvolvedores de datasets biomédicos, descobrir "
                "tarde demais que uma variável traz risco jurídico ou trava o comitê de "
                "ética custa meses de retrabalho. Uma ferramenta automatizada que associa "
                "cada variável planejada ao seu risco regulatório poupa tempo no desenho "
                "do estudo e se integra naturalmente a ontologias da área (GO, HPO e SNOMED CT)."
            ),
            media="workflow_sync_animated.svg",
            media_position="left",
            media_vertical_align="center",
        )

        tabela_bioinfo = {
            "Variável planejada": [
                "sample_processing_batch",
                "patient_zip_code",
                "brca1_mutation_status",
            ],
            "Natureza": [
                "Metadado operacional",
                "Dado geográfico (possível proxy)",
                "Dado genético sensível",
            ],
            "Risco jurídico (LGPD / CEP)": [
                "Baixo (sem titular identificável)",
                "Moderado (risco de reidentificação / viés)",
                "Alto (exige base legal e comitê de ética)",
            ],
            "Ação automatizada": [
                "Aprovar coleta",
                "Sinalizar revisão / generalizar",
                "Restringir / submeter ao CEP",
            ],
        }
        deck.styled_table(
            tabela_bioinfo,
            highlights={
                (col, row): _cell_badge(
                    valores[row],
                    "",
                    HighlightLevel.HIGH
                    if row == 0
                    else (HighlightLevel.MEDIUM if row == 1 else HighlightLevel.LOW),
                )
                for col, valores in tabela_bioinfo.items()
                for row in range(len(valores))
            },
            border="black",
        )

        deck.divider()


if __name__ == "__main__":
    main()
