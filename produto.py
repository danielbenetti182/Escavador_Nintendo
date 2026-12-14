from dataclasses import dataclass


@dataclass
class ProdutoMonitorado:
    nome: str
    link_produto: str
    preco_medio_mercado: float
    preco_atual: float
    percentual_desconto_minimo: float

    #metodo classe: recebe 'self'
    def analise_desconto(self) -> bool:
        if self.preco_medio_mercado <= 0: 
            return False
        diferenca = self.preco_medio_mercado - self.preco_atual
        percentual = (diferenca/self.preco_medio_mercado) * 100
        return percentual >= self.percentual_desconto_minimo


if __name__ == "__main__":
    #testando classe
    jogo_teste = ProdutoMonitorado(
        nome = "Zelda Tears of The Kingdom",
        link_produto="https://www.kabum.com.br/produto/464339/jogo-the-legend-of-zelda-tears-of-the-kingdom-nintendo-switch-midia-fisica",
        preco_medio_mercado=500.00,
        preco_atual=450.00,
        percentual_desconto_minimo=15
    )

    print(jogo_teste)
    print("Está com desconto?", jogo_teste.analise_desconto())