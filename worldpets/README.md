# World Pets

**Cuidados e escolhas inteligentes para cães e gatos em Portugal.**

Blog de guias práticos e comparações para quem vive com animais em Portugal, muitas vezes num apartamento. Monetização por links de afiliado da **Amazon.es** (Programa de Afiliados da Amazon de Espanha), com produtos que entregam em Portugal.

## O que já está feito

O site existe em **português de Portugal** (na raiz) e em **inglês** (na pasta `en/`), com um botão EN/PT no topo de todas as páginas que leva à mesma página na outra língua.

| Página | Português | Inglês |
|---|---|---|
| Página inicial | `index.html` | `en/index.html` |
| Arranhador para apartamento pequeno | `guias/arranhador-apartamento-pequeno.html` | `en/guides/scratching-post-small-flat.html` |
| Transportadoras para gatos | `guias/transportadoras-para-gatos.html` | `en/guides/cat-carriers.html` |
| Camas laváveis para cães | `guias/camas-lavaveis-para-caes.html` | `en/guides/washable-dog-beds.html` |
| Areia espalhada pela casa | `guias/areia-espalhada-pela-casa.html` | `en/guides/cat-litter-tracking.html` |
| Links de afiliado e transparência | `transparencia.html` | `en/affiliate-disclosure.html` |
| Sobre | `sobre.html` | `en/about.html` |
| Privacidade | `privacidade.html` | `en/privacy.html` |

A versão inglesa é pensada para quem fala inglês e vive em Portugal. Os links continuam a ir para a Amazon.es, que pode ser vista em inglês.

Site estático (HTML e CSS). Funciona em qualquer alojamento: HostGator (pasta no cPanel), Netlify, GitHub Pages, etc.

### Como os links de afiliado estão claros
- Aviso no topo de **cada guia**, antes de qualquer link.
- Frase oficial da Amazon no rodapé de **todas as páginas**, em português e na formulação original em espanhol exigida pelo programa da Amazon.es.
- Página própria de transparência e uma frase grande na página inicial: "Se comprar pela Amazon através dos nossos links, recebemos uma comissão. O preço para si é o mesmo."
- Todos os links para a Amazon têm `rel="sponsored nofollow"`.
- Cada guia diz no topo **como foi feito**: os 4 guias atuais estão marcados como "Pesquisa e comparação de características. Não testámos estes produtos em casa."

### Como ativar o ID de afiliado
1. Quando a conta Amazon Afiliados (afiliados.amazon.es) estiver criada, copie o seu ID (ex.: `worldpets-21`).
2. Abra `assets/js/afiliados.js` e escreva-o em `const AMAZON_TAG = '';`
3. Volte a publicar o site. Todos os links passam a levar o ID.

Os links atuais são **pesquisas na Amazon.es** (permitidas pelo programa). Mais tarde podem ser trocados por produtos concretos.

### Regras da Amazon a respeitar
- **Imagens de produtos:** não descarregar fotos da Amazon. Só pela API da Amazon (PA-API / Creators API), que é liberada depois das primeiras vendas. Até lá: fotos próprias ou nenhuma.
- **Preços:** os guias não mostram preços. Se vier a mostrar, têm de vir da API e ter data e hora.
- **Compras próprias** não contam e são proibidas.

## Editar ou criar guias
Todas as páginas são geradas a partir de três ficheiros em `tools/`:
- `conteudo_pt.py`: textos em português (guias e páginas institucionais)
- `conteudo_en.py`: os mesmos textos em inglês, pela mesma ordem
- `gerar.py`: o modelo das páginas, a página inicial nas duas línguas e os textos da interface

Para alterar um texto ou criar um guia novo, edite os ficheiros de conteúdo (um guia novo entra nas duas listas, na mesma posição) e corra, dentro da pasta `worldpets/`:

```
python3 tools/gerar.py
```

O guia novo aparece sozinho na página inicial das duas línguas.

## Por preencher antes de publicar
- **E-mail de contacto:** aparece como espaço a preencher em Sobre, Transparência e Privacidade (procure `e-mail de contacto a definir` em `tools/gerar.py`).
- **Fotografias:** são provisórias (Wikimedia Commons, com crédito no rodapé). Troque por fotos vossas em `assets/img/` e atualize `index.html`.
- **Domínio:** ainda não definido. Depois de escolhido, criar `sitemap.xml` e `robots.txt`, e trocar os links `hreflang` (PT/EN) por endereços completos.
- **Promessa editorial:** a página de transparência diz "Não mostramos produtos que achamos maus por darem comissão" e "Não inventamos opiniões nem testes que não fizemos". Confirme que concorda.

## Plano de 90 dias

| Etapa | O que fazer |
|---|---|
| Definir o foco | Acessórios para cães e gatos em apartamentos: higiene, descanso, brincadeira e transporte. |
| Publicar conteúdo útil | Chegar a 12–15 guias originais antes de pedir a revisão da Amazon (já existem 4). |
| Adicionar afiliação | Inscrever o site na Amazon.es quando já houver conteúdo e divulgação. A revisão pede **3 vendas qualificadas nos primeiros 180 dias**; como regra geral, pelo menos 10 publicações originais e conteúdo recente. |
| Medir resultados | Visitas, cliques para a Amazon, compras qualificadas e comissão por guia (relatórios da Amazon + estatísticas do site). |
| Expandir | Outro país só quando houver guias e categorias com vendas consistentes. |

### Próximos guias (ideias a validar com pesquisa de procura)
5. Fontes de água para gatos: vale a pena?
6. Trela, peitoral ou coleira: o que usar em passeios na cidade
7. Brinquedos para gatos que ficam sozinhos em casa
8. Cortar as unhas ao cão em casa: o que é preciso
9. Escovas para cães e gatos que largam muito pelo
10. Comedouros lentos: para que servem e para que cães
11. Como proteger o sofá do pelo e das unhas
12. Caixas de areia para dois gatos num apartamento
13. Brinquedos para cães que ficam sozinhos em casa
14. Viajar de carro com o cão: o que levar
15. Tapetes higiénicos para cachorros num apartamento

### Diferencial
Fotos próprias, comparações claras e experiência real sempre que possível. Quando não houver teste, o guia diz que é pesquisa e comparação de características.

### Conta de ganhos (ilustrativa, não é previsão)
10 000 visitas/mês × 15% de cliques para a Amazon × 5% de conversão = 75 compras.
75 × €40 de valor elegível médio × 5% de comissão hipotética = **€150/mês**.
As percentagens são ilustrativas e não correspondem a taxas confirmadas de nenhuma categoria.

## Design
Feito com a skill Hallmark (tema Grid) e depois tornado mais colorido: amarelo, coral, verde-menta e azul-céu ao lado do azul ultramarino, cartões arredondados e um aviso de comissão discreto no fim da lista de guias. Tipos Radio Canada Big e Radio Canada.

O logótipo é um cartão com a foto de um corgi (`assets/img/logo-corgi-256.jpg`). As fotos atuais são do Wikimedia Commons, com crédito no rodapé da página inicial:
- cão e gato juntos (abertura): CC BY-SA 4.0, SeanT313
- corgi (logótipo): CC0, Huoadg5888
- gato: CC BY-SA 3.0, Alvesgaspar
- golden retriever: CC BY-SA 4.0, Dietmar Rabich

Quando tiverem fotos próprias, troquem estes ficheiros e atualizem os créditos.
