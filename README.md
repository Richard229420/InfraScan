# InfraScan

Sistema automatizado de inventário de hardware e software. Fase 1, versão 0.0.1.

## Desenvolvimento

Requisitos: Linux, Python >= 3.11, Git, Bash e acesso ao índice Python.

```bash
bash scripts/bootstrap.sh
source .venv/bin/activate
infrascan --help
infrascan --version
python -m infrascan --version
bash scripts/check.sh
```

A CLI inicial oferece ajuda e versão. Ainda não coleta dados, não abre conexões de rede nem utiliza banco de dados. O arquivo TOML é apenas um exemplo reservado para fases futuras.

## Arquitetura e planejamento

Consulte `docs/architecture/overview.md`, `docs/requirements/baseline.md`, `docs/adr/0001-baseline.md`, `docs/security/threat-model.md`, `docs/testing/test-plan.md` e `docs/roadmap.md`. A especificação extensa da Fase 0 permanece na conversa original; os documentos deste pacote são sua síntese inicial, não uma transcrição integral.

Licença MIT proposta, ainda não formalizada pelo titular dos direitos.
