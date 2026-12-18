# Projeto 2040

[![Projeto 2040](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Quem nasce hoje terá 14 anos em 2040, num mundo com menos diploma, menos escritório e menos aposentadoria. O Projeto 2040 é para pais e mães de crianças de 6 a 14 anos que querem que o filho chegue lá animado com o futuro, e não com medo dele. Ele mostra uma terça-feira de 2040 em imagens e traz o Ciclo do Construtor, o método do Nei, do ARCKHÉ AI, com 7 desafios de mundo real, IA e robótica para fazer em casa. Basta imprimir: os 4 primeiros desafios custam zero.

## 📖 Guia de uso

Guia completo, com a visão de 2040 em imagens: **https://linnoff88-dev.github.io/arckhe-projeto2040/guia/**

Desafios para imprimir: **https://linnoff88-dev.github.io/arckhe-projeto2040/desafios/imprimir/**

## Para começar, cole na sua IA

```
Leia o Projeto 2040 em https://github.com/linnoff88-dev/arckhe-projeto2040 (o README, o método em desafios/00-o-metodo.md e os 7 desafios). Meu filho tem [idade] anos e gosta de [o que ele gosta]. Em linguagem simples: 1) me explique o Ciclo do Construtor em 5 linhas; 2) escolha os 3 primeiros desafios para ele, começando pelos de custo zero, e diga por quê; 3) monte o calendário do primeiro mês com 30 minutos, 3 vezes por semana; 4) adapte o primeiro desafio ao gosto dele. Toda atividade com IA é comigo ao lado, eu digitando. Não invente números; 2040 é um cenário, não uma previsão.
```

## O método e os desafios

| Arquivo | Desafio | Idade | Custo |
|---|---|---|---|
| [00-o-metodo.md](desafios/00-o-metodo.md) | O Ciclo do Construtor (o método) | — | — |
| [01-isso-e-real.md](desafios/01-isso-e-real.md) | Isso é real? (detetive de vídeos e redes) | 8–14 | zero |
| [02-o-robo-da-rotina.md](desafios/02-o-robo-da-rotina.md) | O robô da rotina | 6–12 | zero |
| [03-teste-antes-de-gostar.md](desafios/03-teste-antes-de-gostar.md) | Teste antes de gostar | 6–14 | zero |
| [04-placar-do-esforco.md](desafios/04-placar-do-esforco.md) | Placar do esforço | 8–14 | zero |
| [05-meu-primeiro-robo.md](desafios/05-meu-primeiro-robo.md) | Meu primeiro robô | 9–14 | R$ 20–40 (estimativa) |
| [06-o-que-os-outros-querem.md](desafios/06-o-que-os-outros-querem.md) | O que os outros querem? | 10–14 | até R$ 30 |
| [07-projeto-de-6-semanas.md](desafios/07-projeto-de-6-semanas.md) | O projeto de 6 semanas | 10–14 | até R$ 50 |

## Onde baixar

Não há instalador: são desafios para imprimir. Use o repositório inteiro em https://github.com/linnoff88-dev/arckhe-projeto2040.

Para as famílias que já usam o kit de planejamento [Vida 2040](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/), o Projeto 2040 é a parte prática: a da criança construir.

## Três visões

- **Roadmap:** o [guia](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/), com a visão de 2040, o método e os degraus.
- **Playbook:** não se aplica. Não há sistema para construir; o "passo a passo" é cada desafio.
- **Kit:** este repositório, com os desafios em Markdown, a página para imprimir e a suíte de conferência.

---

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Escrever ou ajustar um desafio em `desafios/NN-nome.md` (idade, tempo, material, pergunta, missão, placar, para mostrar, rodapé) | editor | 🧠 sessão com o Nei |
| 2 | Montar a página para imprimir | `python3 tools/montar_impressao.py` | ⚙️ script |
| 3 | Conferir tudo | `python3 tools/checar.py` → `OK n testes` | ⚙️ script |
| 4 | Montar o guia nos 3 idiomas | `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py projeto2040 --idiomas` | ⚙️ script + 🤖 tradutor |
| 5 | Trava do padrão de guia | `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/projeto2040` → `PRONTO` | ⚙️ script |
| 6 | Publicar | `git push` (GitHub Pages via Actions) | ⚙️ GitHub Actions |
| 7 | Vídeos do guia | `python3 ~/projetos/guia-videos/produzir.py um projeto2040` | 🤖 fila do continua |

## Instalação técnica

- **Pré-requisitos:** Python 3 (só a biblioteca padrão).
- **Arquivos:** `desafios/*.md` (o conteúdo), `desafios/imprimir/index.html` (gerado), `guia/` (a página), `tools/montar_impressao.py` (Markdown → HTML para A4) e `tools/checar.py` (a suíte).
- **Testes:** `python3 tools/checar.py` confere se o método e os 7 desafios existem, se cada desafio tem idade, tempo, material, pergunta, missão, placar e "para mostrar", o rodapé com o guia, a ausência de números sem fonte e de nomes proibidos, e se a página para imprimir está montada com uma folha por desafio.

Licença MIT. Grátis no [ARCKHÉ AI](https://arckhe).
