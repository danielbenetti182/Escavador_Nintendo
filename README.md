# Escavador Nintendo

Sistema em Java que monitora preços de jogos de Nintendo Switch no Mercado Livre, identificando promoções reais (comparando com o preço médio de mercado) para divulgação como afiliado.

## Status do projeto

🚧 **Em desenvolvimento — projeto de estudos.**

Atualmente implementado:
- [x] Classe `ProdutoMonitorado` com atributos básicos de um produto
- [x] Construtor
- [x] Lógica de detecção de promoção (`estaEmPromocao()`), comparando preço atual, preço médio de mercado e um percentual mínimo de desconto configurável
- [x] Testes manuais (caso positivo e negativo) via `main`

Próximos passos planejados:
- [ ] Integração com a API do Mercado Livre para consulta de preços reais
- [ ] Persistência de dados (arquivo ou banco de dados)
- [ ] Geração automática/assistida de link de afiliado
- [ ] Notificação automática quando uma promoção real for encontrada

## Tecnologias

- **Java** (puro, sem framework por enquanto — sendo introduzido gradualmente conforme aprendizado)
- IntelliJ IDEA

## Como funciona (por enquanto)

A classe `ProdutoMonitorado` representa um jogo monitorado, com:

- `nome`, `linkProduto`: identificação do produto
- `precoAtual`, `precoMedioMercado`: valores para comparação
- `percentualDescontoMinimo`: limiar configurável para considerar algo "promoção de verdade"

O método `estaEmPromocao()` calcula o percentual de desconto real (`(precoMedioMercado - precoAtual) / precoMedioMercado * 100`) e compara com o mínimo aceitável definido.

## Sobre o desenvolvimento

Este é um projeto pessoal de aprendizado, feito por um estudante de Análise e Desenvolvimento de Sistemas.
O desenvolvimento contou com apoio do Claude como tutor: os conceitos foram explicados e o código foi escrito e testado pelo autor, com revisão e correção guiada em cada etapa — não gerado automaticamente. O objetivo é usar o projeto tanto para aprender Java na prática quanto para montar uma base real de negócio.

## Autor

Daniel Benetti — [github.com/danielbenetti182](https://github.com/danielbenetti182)