# 1ntruder Framework Components

Este repositório implementa uma base **defensiva** inspirada no fluxo de pentest, com foco em planejamento, coleta, detecção de CVEs e relatório.

## Componentes implementados

- `1ntruderPlans` (`OneNtruderPlans`): define escopo, alvos e tipo de teste.
- `1ntruderCollection` (`OneNtruderCollection`): agrega dados passivos e autorizados.
- `Sherlock1ntruder`: consulta CVEs via NVD API por tecnologia.
- `Reporter1ntruder`: gera relatório em Markdown.
- `1ntruderDB` (`OneNtruderDB`): catálogo de CVEs para tecnologias de bancos de dados.

## Scripts adicionais

- `scripts/metasploit_wmap_analyzer.py`: analisa `wmap.rb` do Metasploit para mapear técnicas de **checagem**.
- `scripts/model_bootstrap.py`: baixa modelo pequeno no Ollama e monta dataset-semente para orquestração de LLMs.

## Uso rápido

```bash
python -m pip install requests
python scripts/metasploit_wmap_analyzer.py
```

> Aviso: o código foi projetado para auditoria autorizada e não inclui execução de exploits.
