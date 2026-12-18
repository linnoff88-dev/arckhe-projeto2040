# Project 2040

[![Project 2040](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A child born today will be 14 in 2040, in a world with fewer diplomas, fewer offices, and fewer retirements. Project 2040 is for parents of children ages 6 to 14 who want their kids to reach that year feeling excited about the future instead of afraid of it. It shows what a Tuesday in 2040 might look like through images and introduces the Builder’s Cycle, a method created by Nei from ARCKHÉ AI, with 7 challenges to do at home involving real-world tasks, AI, and robotics. Just print them out. The first 4 challenges are free.

## 📖 User guide

The complete guide illustrates what life in 2040 could look like. **https://linnoff88-dev.github.io/arckhe-projeto2040/guia/en/**

Printable challenges **https://linnoff88-dev.github.io/arckhe-projeto2040/desafios/imprimir/**

## To get started, paste this into your AI assistant

```
Read Project 2040 at https://github.com/linnoff88-dev/arckhe-projeto2040 (the README, the method in desafios/00-o-metodo.md, and the 7 challenges). My child is [age] years old and likes [what they like]. In plain language: 1) explain the Builder’s Cycle to me in 5 lines; 2) choose the first 3 challenges for my child, starting with the free ones, and tell me why you chose them; 3) make a schedule for the first month with 30-minute sessions, 3 times a week; 4) adapt the first challenge to my child’s interests. For every AI activity, I’ll sit beside my child and do the typing. Don’t make up numbers. Treat 2040 as a scenario, not a prediction.
```

## The method and the challenges

| File | Challenge | Age | Cost |
|---|---|---|---|
| [00-o-metodo.md](desafios/00-o-metodo.md) | The Builder’s Cycle (the method) | — | — |
| [01-isso-e-real.md](desafios/01-isso-e-real.md) | Is This Real? (play detective with videos and social media) | 8–14 | free |
| [02-o-robo-da-rotina.md](desafios/02-o-robo-da-rotina.md) | The Daily Routine Robot | 6–12 | free |
| [03-teste-antes-de-gostar.md](desafios/03-teste-antes-de-gostar.md) | Try It Before You Decide If You Like It | 6–14 | free |
| [04-placar-do-esforco.md](desafios/04-placar-do-esforco.md) | The Effort Scoreboard | 8–14 | free |
| [05-meu-primeiro-robo.md](desafios/05-meu-primeiro-robo.md) | My First Robot | 9–14 | R$ 20–40 (estimate) |
| [06-o-que-os-outros-querem.md](desafios/06-o-que-os-outros-querem.md) | What Do Other People Want? | 10–14 | up to R$ 30 |
| [07-projeto-de-6-semanas.md](desafios/07-projeto-de-6-semanas.md) | The 6-Week Project | 10–14 | up to R$ 50 |

## Where to download

The challenges are ready to print and require no installer. Use the full repository at https://github.com/linnoff88-dev/arckhe-projeto2040.

For families already using the [Vida 2040](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/) planning kit, Project 2040 is the hands-on part where children get to build things.

## Three views

- **Roadmap** · The [guide](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/en/) shows the vision for 2040, the method, and the steps along the way.
- **Playbook** · Each challenge has its own step-by-step instructions. There’s no system to build.
- **Kit** · This repository includes the challenges in Markdown, the printable page, and the test suite.

---

## The process from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Write or revise a challenge in `desafios/NN-nome.md` (age, time, materials, question, mission, scoreboard, what to show, footer) | editor | 🧠 session with Nei |
| 2 | Generate the printable page | `python3 tools/montar_impressao.py` | ⚙️ script |
| 3 | Run all checks | `python3 tools/checar.py` → `OK n testes` | ⚙️ script |
| 4 | Build the guide in all 3 languages | `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py projeto2040 --idiomas` | ⚙️ script + 🤖 translator |
| 5 | Check that the guide meets the required standard | `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/projeto2040` → `PRONTO` | ⚙️ script |
| 6 | Publish | `git push` (GitHub Pages via Actions) | ⚙️ GitHub Actions |
| 7 | Produce the guide videos | `python3 ~/projetos/guia-videos/produzir.py um projeto2040` | 🤖 continua queue |

## Technical setup

- **Prerequisites** · Python 3 (standard library only).
- **Files** · `desafios/*.md` (content), `desafios/imprimir/index.html` (generated), `guia/` (the guide page), `tools/montar_impressao.py` (Markdown → HTML for A4), and `tools/checar.py` (the test suite).
- **Tests** · `python3 tools/checar.py` verifies that the method and all 7 challenges exist, that each challenge includes age, time, materials, a question, a mission, a scoreboard, a “what to show” section, and a footer linking to the guide, that there are no unsourced numbers or prohibited names, and that the printable page has one sheet per challenge.

MIT license. Free at [ARCKHÉ AI](https://arckhe).