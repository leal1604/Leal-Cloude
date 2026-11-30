# Vale o Clique, nova versão (v2)

Redesenho completo do valeoclique.net feito com a skill Hallmark. Mantém todo o conteúdo e todas as funções do site atual: pesquisa, categorias, filtros (preço, avaliação), ordenação, favoritos, partilha no WhatsApp, gaveta do menu e filtros no telemóvel, links de afiliado e textos legais.

## O que mudou
- **Marca mantida:** azul-escuro, laranja e o logótipo do cursor com raios.
- **Tipografia de revista:** títulos em Newsreader e texto em Public Sans (Google Fonts).
- **Cartões de produto:** o lugar no ranking (#1, #2…) aparece em número grande; no telemóvel, cada produto ocupa uma linha, com a foto à esquerda.
- **Botões laranja legíveis:** texto azul-escuro sobre o laranja (antes era branco sobre laranja, com pouco contraste).
- **"Porque confiar"** em linhas, e "Como funciona", "Sobre nós" e "Política de privacidade" como lista que abre e fecha.
- **Correções:** contraste dos campos, anéis de foco visíveis no teclado e a página já não desliza para os lados em ecrãs pequenos.

## Fotos dos produtos (regras da Amazon)
Em `products.json` há um interruptor novo:

```json
"mostrarImagens": true,
```

Mude para `false` e as fotos da Amazon passam a ícones da categoria. Pelas regras do Programa de Afiliados, as fotos só devem ser usadas quando vierem da API da Amazon.

## Como publicar
1. No cPanel da HostGator, faça uma cópia de segurança da pasta atual do site.
2. Suba os ficheiros desta pasta para a raiz do valeoclique.net, substituindo `index.html`, `products.json` e a pasta `assets/`. Os ficheiros `assets/css/tokens.css` e `assets/css/base.css` são novos.
3. Não mexa na pasta `/blog/` (WordPress).

A pasta `.hallmark/` serve só para as verificações de design e não precisa de ir para o servidor.
