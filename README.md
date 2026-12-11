# Escavador Nintendo

Pipeline de dados e bot de monitoramento de ofertas em **Python** focado em jogos e acessórios de Nintendo Switch, identificando promoções reais (comparando com o preço médio de referência) para divulgação segura como afiliado.

## Status do projeto

🚧 **Em desenvolvimento — projeto de estudos (Semana 1 concluída).**

> **Nota de arquitetura:** O projeto foi inicialmente prototipado em Java (modelagem da regra de desconto) e reestruturado do zero em **Python** com foco em fluxo de dados (**ETL**: *Extract, Transform, Load*). Para respeitar os termos de uso das plataformas e evitar bloqueios (`403`) ou risco de banimento de conta de afiliado, o sistema prioriza o consumo de **Feeds RSS/XML públicos** e **APIs oficiais de afiliados** em vez de raspagem direta de HTML de marketplaces.

Atualmente implementado (Semana 1):
- [x] Ambiente isolado configurado com `.venv` e gerenciamento de dependências (`requests`, `beautifulsoup4`, `lxml`)
- [x] Extração e parsing de páginas HTML de treino (`books.toscrape.com`) com tratamento de encoding (`UTF-8`) e conversão de preços para `float`
- [x] Leitor de Feed RSS/XML público com filtragem dinâmica por palavras-chave do nicho Nintendo (`radar_rss.py`)

Próximos passos planejados:
- [ ] **Semana 2 (Transform):** Portar o modelo `ProdutoMonitorado` para Python (`@dataclass`) com cálculo de desconto real (`esta_em_promocao()`) e catálogo de referência em JSON
- [ ] **Semana 3 (Load):** Persistência do histórico de preços em **MySQL** (evitando alertas duplicados) e disparo automático de alertas formatados via Bot do Telegram
- [ ] **Semana 4 (Automação):** Agendamento recorrente de execução, modularização e integração com APIs oficiais de afiliados

## Tecnologias

- **Python 3** (ambiente virtual `.venv`)
- **Requests** (requisições HTTP)
- **BeautifulSoup4 + lxml** (parsing de HTML e XML/RSS)
- **MySQL** *(planejado para persistência e histórico de preços)*
- **VS Code** & **Git/GitHub**

## Arquitetura do Fluxo (ETL)

1. **Extract (Extração):** Consulta feeds RSS/XML públicos de ofertas e APIs permitidas via `requests` e extrai títulos, links e valores com `BeautifulSoup`.
2. **Transform (Transformação):** Filtra produtos relevantes do universo Nintendo, higieniza strings monetárias e compara o valor encontrado com o preço médio de referência e o percentual mínimo de desconto configurável.
3. **Load (Carga & Disparo):** Registra o histórico no banco de dados MySQL para controle de duplicidade e envia alertas prontos para conversão de link de afiliado e divulgação.

## Sobre o desenvolvimento

Este é um projeto pessoal de aprendizado desenvolvido por um estudante de Análise e Desenvolvimento de Sistemas (FATEC Santana de Parnaíba)


## Autor

Daniel Benetti — [github.com/danielbenetti182](https://github.com/danielbenetti182)
