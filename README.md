# maquete-vira-filme — o Blender dirige, a IA filma

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![maquete-vira-filme](guia/assets/banner.jpg)](https://inematds.github.io/maquete-vira-filme/guia/)

🎬 Vídeo: https://www.youtube.com/watch?v=tTUd_Y7pAh8 · Short: https://youtube.com/shorts/EzEQDT69E0g

## O que é

**Você quer um filme de IA em que o personagem tenha o mesmo rosto em todas as cenas e a câmera fique onde você mandou.**
Pare de pedir o filme inteiro para o gerador de vídeo. Neste kit gratuito, o método é **maquete vira filme**: o Blender monta uma maquete cinza de cada cena (câmera, lugar de cada coisa, tempo), uma ficha guarda o rosto de cada personagem e a IA só pinta por cima. Ele traz:

- **`blender/maquete.py`**: transforma um `cenas.json` na maquete cinza, com uma câmera por cena, bonecos no tamanho real, o quadro de cada cena, o mesmo quadro vazio e o clipe cinza;
- **`ferramentas/valida_cenas.py`**: confere as regras de cinema antes de abrir o Blender (3 a 6 s por cena, nunca dois planos iguais em seguida, close cedo, salto que passa o buraco);
- **`ferramentas/filme.py`**: clipe a partir dos quadros, tira de conferência de movimento, emendas, montagem e som (uma trilha, um som por impacto, −16 LUFS), tudo no ffmpeg;
- **o Estúdio do filme** (`estudio/`): app no seu computador para personagens, cenas, quadros iniciais A/B, clipes, lista de cortes e os prompts;
- **os 12 passos com os prompts prontos** em português (`PROMPTS.md`), da ficha do personagem ao som.

Você decide e aprova; quem escreve o código e roda o Blender é o Claude Code ou o Codex. Guia completo: https://inematds.github.io/maquete-vira-filme/guia/

## Para começar: cole este pedido no Claude Code (ou no Codex)

```text
Leia o repositório https://github.com/inematds/maquete-vira-filme (README, PROMPTS.md, blender/maquete.py e exemplos/a-ponte/cenas.json). Confira se o Blender e o ffmpeg estão instalados e me diga as versões. Rode os testes (python3 -m unittest discover -s testes). Depois me pergunte a história do meu filme em uma frase e as cenas, escreva o meu cenas.json, rode o valida_cenas.py e a maquete com --escala 0.5, e me mostre um quadro de cada cena. ESPERE o meu OK antes de gerar clipes. Não instale nem baixe nada sem o meu sim.
```

## Quanto custa

O guia, o kit e o Blender são grátis. Você precisa de um plano pago do Claude ou do ChatGPT e paga à parte o gerador de vídeo e, se não vier no seu plano, o de imagem. O kit não cobra por uso, mas o gerador pode cobrar por clipe: confira o preço no site oficial.

- **🧠 IA:** O Claude Code ou o Codex escreve a lista de cenas, roda os comandos e lista os sons. Se você gerar imagens pelo ChatGPT ou Codex, elas também gastam o limite do plano.
- **⚙️ Programa, sem IA:** A maquete no Blender, a conferência das cenas, a montagem, o som e o Estúdio do filme rodam no seu computador. Refazer não gasta IA.
- **🔌 Serviço externo:** O kit não chama nenhuma API. Você usa por fora o gerador de vídeo e, se quiser, outro de imagem. Eles podem cobrar por uso: confira no site oficial.

## O que vem no kit

Este kit serve para planejar seu filme de IA antes de pagar pelos clipes: você acerta a câmera numa maquete cinza e leva a mesma ficha do personagem em todo pedido. Para isso, você recebe:

**As peças principais**

- **[Montador da maquete cinza](blender/maquete.py)**: monta cada cena no Blender com câmera e bonecos, e salva um quadro com eles, um vazio e, se você pedir, o movimento.
- **[Conferência das cenas](ferramentas/valida_cenas.py)**: confere a lista de cenas antes do Blender: duração de 3 a 6 s, planos iguais seguidos e falta de close no começo.
- **[12 passos com pedidos prontos](PROMPTS.md)**: traz os textos para copiar e preencher, da ficha do personagem ao som e à voz, com o que conferir em cada passo.
- **[Estúdio do filme](estudio/index.html)**: abre no navegador uma tela para guardar fichas, cenas, quadros iniciais A e B e clipes, e copiar os pedidos.
- **[Conferência de movimento e emendas](ferramentas/filme.py)**: põe quadros da maquete e do clipe na mesma imagem, e mostra o fim de um clipe ao lado do começo do outro.
- **[Montagem e som](ferramentas/filme.py)**: junta os clipes na ordem da lista e mistura a sua trilha com os seus efeitos, no volume e no segundo que você marcou.

**O que vem junto**

- **[Filme de exemplo em 4 cenas](exemplos/a-ponte/cenas.json)**: mostra uma lista de cenas já preenchida, com câmera, bonecos e cenário, para a sua IA seguir o mesmo formato.
- **[Maquete do exemplo já pronta](prova/a-ponte)**: mostra o que sai do Blender: os quadros, os quadros vazios, os dados de cada cena e os clipes cinzas.
- **[Duas imagens feitas a partir da maquete](prova/ia)**: mostra a foto de um lugar e um quadro inicial criados por IA a partir dos quadros cinzas do exemplo.
- **[Lista de limites](LIMITES.md)**: diz o que foi testado e o que não foi, como os clipes no gerador de vídeo e a voz com a boca sincronizada.
- **[17 testes automáticos](testes/test_filme.py)**: confere no seu computador se as ferramentas, o Estúdio e a maquete funcionam, sem gastar com gerador.

## O processo, do início ao fim

| # | passo | comando | quem faz |
|---|---|---|---|
| 1 | ficha de cada personagem (frente, costas, rosto), gere várias e trave uma | prompt 01 em `PROMPTS.md`, no gerador de imagem | 🧠 você |
| 2 | escrever as cenas e o `cenas.json` | prompt 03 | 🧠 você + 🤖 Claude/Codex |
| 3 | conferir as regras de cinema | `python3 ferramentas/valida_cenas.py cenas.json` | ⚙️ script |
| 4 | montar a maquete cinza e aprovar um quadro por cena | `blender -b --factory-startup -P blender/maquete.py -- cenas.json maquete/ --escala 0.5` | ⚙️ script + 🧠 você |
| 5 | gerar os clipes cinzas (só depois do OK) | o mesmo comando com `--clipes`, depois `python3 ferramentas/filme.py clipe maquete/c1-clipe maquete/c1.mp4` | ⚙️ script |
| 6 | foto do lugar de cada cena (quadro vazio → lugar real) | prompt 04, no gerador de imagem | 🧠 você |
| 7 | quadro inicial de cada cena, opções A e B | prompt 05 | 🧠 você |
| 8 | clipes: close pela maquete, ação pelo quadro inicial | prompts 06 e 07, no gerador de vídeo | 🧠 você |
| 9 | conferir movimento e emendas | `python3 ferramentas/filme.py tira …` e `… pontas …` | ⚙️ script + 🧠 você |
| 10 | montar | `python3 ferramentas/filme.py junta lista.txt filme-sem-som.mp4` | ⚙️ script |
| 11 | som: lista de deixas e mixagem em −16 LUFS | prompt 10 + `python3 ferramentas/filme.py som filme-sem-som.mp4 deixas.json filme.mp4` | 🤖 Claude/Codex + ⚙️ script |
| 12 | voz própria e boca sincronizada (opcional) | prompt 11 | 🧠 você |

Tudo isso organizado numa tela: `python3 estudio/servidor.py` e abra http://127.0.0.1:4870

## Instalação técnica

### Pré-requisitos

- **Python 3** (já vem no Mac e no Linux; no Windows, python.org).
- **Blender** (grátis, blender.org). Testado aqui no 4.0.2; o script também foi escrito para o 5.x. Roda sem janela e sem placa de vídeo (motor Workbench).
- **ffmpeg** (grátis).
- **Claude Code ou Codex**, para escrever o `cenas.json`, rodar os comandos e as deixas de som.
- Um **gerador de imagem** que aceite imagem de referência e um **gerador de vídeo** que aceite imagem inicial (exemplos: o image_gen do ChatGPT/Codex; Kling ou Seedance para vídeo). Esses são pagos à parte e ficam fora do kit.

### Arquivos

| arquivo | o que é |
|---|---|
| `blender/maquete.py` | `cenas.json` → quadro, quadro vazio, ficha JSON e clipe cinza de cada cena |
| `exemplos/a-ponte/cenas.json` | filme de exemplo: 4 cenas (uma entregadora e o cachorro fogem da cheia pela ponte velha) |
| `ferramentas/valida_cenas.py` | regras de cinema antes do Blender |
| `ferramentas/filme.py` | `clipe`, `tira`, `pontas`, `junta`, `som` |
| `metodo/metodo.json` | os 12 passos e os prompts (fonte única) |
| `PROMPTS.md` | os mesmos 12 passos para ler e copiar (gerado do JSON) |
| `estudio/` | o Estúdio do filme: `servidor.py` (só biblioteca padrão, escuta só no seu computador) + `index.html` |
| `prova/` | a maquete do exemplo de verdade: quadros, quadros vazios, fichas e `maquete-a-ponte.mp4` |
| `LIMITES.md` | o que este kit não faz e o que não foi testado aqui |
| `testes/` | 17 testes |

### Teste rápido (1 minuto)

```bash
python3 -m unittest discover -s testes
python3 ferramentas/valida_cenas.py exemplos/a-ponte/cenas.json
blender -b --factory-startup -P blender/maquete.py -- exemplos/a-ponte/cenas.json /tmp/maquete --escala 0.5
```

Medido aqui (Blender 4.0.2, só CPU): as 4 cenas do exemplo, com clipes, em 57 s e menos de 0,5 GB de memória.

## Por que a maquete cinza

- **A câmera fica sua.** O gerador de vídeo inventa ângulo quando não tem referência. A maquete fixa lente, altura e para onde olha.
- **O rosto não muda.** A ficha vai em todo pedido; o quadro inicial junta ficha + lugar + câmera numa imagem só.
- **Errar custa pouco.** Corrigir uma câmera na maquete leva segundos e não gasta nada; corrigir num clipe pago custa outro clipe.
- **Boneco sem perna.** O gerador copia todo movimento que vê: perna dura na maquete vira corrida dura no filme. Por isso os bonecos só deslizam, e em ação grande o clipe começa pelo quadro inicial, sem a maquete.

## Outros kits de filme do INEMA

| kit | quando usar |
|---|---|
| [filme-blender-claude](https://github.com/inematds/filme-blender-claude) | o filme inteiro sai do Blender, em 3D, sem gerador de vídeo |
| **maquete-vira-filme** (este) | filme com cara de filmagem real: o Blender só planeja, a IA dá o visual |

## Licença

MIT. Os prompts, o código, o exemplo e a prova são do INEMA.
