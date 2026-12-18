# Proyecto 2040

[![Proyecto 2040](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quien nazca hoy tendrá 14 años en 2040, en un mundo con menos títulos, menos oficinas y menos jubilaciones. El Proyecto 2040 es para madres y padres de niños de 6 a 14 años que quieren que sus hijos lleguen a ese momento con ilusión por el futuro, sin miedo. Muestra en imágenes un martes de 2040 y presenta el Ciclo del Constructor, el método de Nei, de ARCKHÉ AI, con 7 retos del mundo real, de IA y de robótica para hacer en casa. Basta con imprimirlos. Los 4 primeros retos son gratuitos.

## 📖 Guía de uso

La guía completa muestra en imágenes cómo sería 2040. **https://linnoff88-dev.github.io/arckhe-projeto2040/guia/es/**

Retos para imprimir  
**https://linnoff88-dev.github.io/arckhe-projeto2040/desafios/imprimir/**

## Para empezar, pega esto en tu IA

```
Lee el Proyecto 2040 en https://github.com/linnoff88-dev/arckhe-projeto2040 (el README, el método en desafios/00-o-metodo.md y los 7 retos). Mi hijo tiene [edad] años y le gusta [lo que le gusta]. Usa un lenguaje sencillo. 1) Explícame el Ciclo del Constructor en 5 líneas. 2) Elige los 3 primeros retos para él, empezando por los gratuitos, y dime por qué. 3) Prepara el calendario del primer mes con sesiones de 30 minutos, 3 veces por semana. 4) Adapta el primer reto a sus gustos. En toda actividad con IA estaré a su lado y escribiré yo. No inventes cifras. Presenta 2040 como un escenario posible.
```

## El método y los retos

| Archivo | Reto | Edad | Costo |
|---|---|---|---|
| [00-o-metodo.md](desafios/00-o-metodo.md) | El Ciclo del Constructor (el método) | — | — |
| [01-isso-e-real.md](desafios/01-isso-e-real.md) | ¿Esto es real? (detective de videos y redes sociales) | 8–14 | cero |
| [02-o-robo-da-rotina.md](desafios/02-o-robo-da-rotina.md) | El robot de la rutina | 6–12 | cero |
| [03-teste-antes-de-gostar.md](desafios/03-teste-antes-de-gostar.md) | Ponlo a prueba antes de darle «Me gusta» | 6–14 | cero |
| [04-placar-do-esforco.md](desafios/04-placar-do-esforco.md) | Marcador del esfuerzo | 8–14 | cero |
| [05-meu-primeiro-robo.md](desafios/05-meu-primeiro-robo.md) | Mi primer robot | 9–14 | R$ 20–40 (estimación) |
| [06-o-que-os-outros-querem.md](desafios/06-o-que-os-outros-querem.md) | ¿Qué quieren los demás? | 10–14 | hasta R$ 30 |
| [07-projeto-de-6-semanas.md](desafios/07-projeto-de-6-semanas.md) | El proyecto de 6 semanas | 10–14 | hasta R$ 50 |

## Dónde descargarlo

Los retos se descargan listos para imprimir, sin instalación. Usa el repositorio completo en https://github.com/linnoff88-dev/arckhe-projeto2040.

Para las familias que ya usan el kit de planificación [Vida 2040](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/), el Proyecto 2040 es la parte práctica, donde sus hijos se ponen a construir.

## Tres perspectivas

- **Roadmap.** La [guía](https://linnoff88-dev.github.io/arckhe-projeto2040/guia/es/) reúne la visión de 2040, el método y las etapas.
- **Playbook.** No aplica. Cada reto incluye su propio paso a paso.
- **Kit.** Este repositorio contiene los retos en Markdown, la página para imprimir y la suite de comprobación.

---

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Escribir o ajustar un reto en `desafios/NN-nome.md` (edad, tiempo, materiales, pregunta, misión, marcador, qué mostrar y pie de página) | editor | 🧠 sesión con Nei |
| 2 | Generar la página para imprimir | `python3 tools/montar_impressao.py` | ⚙️ script |
| 3 | Comprobar todo | `python3 tools/checar.py` → `OK n testes` | ⚙️ script |
| 4 | Generar la guía en los 3 idiomas | `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py projeto2040 --idiomas` | ⚙️ script + 🤖 traductor |
| 5 | Comprobar que la guía cumple el estándar | `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/projeto2040` → `PRONTO` | ⚙️ script |
| 6 | Publicar | `git push` (GitHub Pages mediante Actions) | ⚙️ GitHub Actions |
| 7 | Videos de la guía | `python3 ~/projetos/guia-videos/produzir.py um projeto2040` | 🤖 cola de continua |

## Instalación técnica

- **Requisitos.** Python 3 (solo la biblioteca estándar).
- **Archivos.** `desafios/*.md` (el contenido), `desafios/imprimir/index.html` (archivo generado), `guia/` (la página), `tools/montar_impressao.py` (Markdown → HTML para A4) y `tools/checar.py` (la suite).
- **Pruebas.** `python3 tools/checar.py` comprueba que existan el método y los 7 retos, que cada reto incluya edad, tiempo, materiales, pregunta, misión, marcador, un apartado sobre qué mostrar y un pie de página con el enlace a la guía. También verifica que no haya cifras sin fuente ni nombres prohibidos y que la página para imprimir tenga una hoja por reto.

Licencia MIT. Gratis en [ARCKHÉ AI](https://arckhe).