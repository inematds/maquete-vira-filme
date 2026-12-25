# maquete-vira-filme — Blender directs, AI films

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![maquete-vira-filme](guia/assets/banner-en.jpg)](https://inematds.github.io/maquete-vira-filme/guia/en/)

🎬 Video: https://www.youtube.com/watch?v=tTUd_Y7pAh8 · Short: https://youtube.com/shorts/EzEQDT69E0g

## What it is

**You want an AI film where the character has the same face in every scene and the camera stays where you put it.**
Stop asking the video generator for the whole film. In this free kit, the method is **model becomes film**: Blender builds a gray model of each scene (camera, where each thing goes, timing), a sheet keeps each character's face, and the AI only paints over it. It includes:

- **`blender/maquete.py`**: turns a `cenas.json` into the gray model, with one camera per scene, mannequins at real size, the frame of each scene, the same empty frame, and the gray clip;
- **`ferramentas/valida_cenas.py`**: checks the cinema rules before opening Blender (3 to 6 s per scene, never two identical shots in a row, early close-up, a jump that crosses the gap);
- **`ferramentas/filme.py`**: clip from the frames, motion check strip, joins, assembly and sound (one soundtrack, one sound per impact, −16 LUFS), all in ffmpeg;
- **the Film Studio** (`estudio/`): an app on your computer for characters, scenes, A/B starting frames, clips, cut list and the prompts;
- **the 12 steps with ready-made prompts** in Portuguese (`PROMPTS.md`), from the character sheet to the sound.

You decide and approve; Claude Code or Codex writes the code and runs Blender. Full guide: https://inematds.github.io/maquete-vira-filme/guia/en/

## To get started: paste this request into Claude Code (or Codex)

```text
Read the repository https://github.com/inematds/maquete-vira-filme (README, PROMPTS.md, blender/maquete.py and exemplos/a-ponte/cenas.json). Check that Blender and ffmpeg are installed and tell me the versions. Run the tests (python3 -m unittest discover -s testes). Then ask me for the story of my film in one sentence and the scenes, write my cenas.json, run valida_cenas.py and the model with --escala 0.5, and show me one frame of each scene. WAIT for my OK before generating clips. Do not install or download anything without my yes.
```

## How much it costs

The guide, the kit, and Blender are free. You need a paid Claude or ChatGPT plan, and you pay separately for the video generator and, if it isn't included in your plan, the image generator. The kit doesn't charge per use, but the generator may charge per clip: check the price on the official site.

- **🧠 AI:** Claude Code or Codex writes the scene list, runs the commands, and lists the sounds. If you generate images through ChatGPT or Codex, they also count against your plan's limit.
- **⚙️ Software, no AI:** The mockup in Blender, the scene checks, the editing, the sound, and the Film Studio run on your computer. Redoing them doesn't use any AI.
- **🔌 External service:** The kit doesn't call any API. You use the video generator on your own and, if you want, a separate image generator. They may charge per use: check the official site.

## What’s in the kit

This kit helps you plan your AI film before paying for the clips: you get the camera right in a gray mockup and take the same character sheet into every request. Here’s what you get:

**The main pieces**

- **[Gray mockup builder](blender/maquete.py)**: builds each scene in Blender with the camera and dummies, and saves one frame with them, one empty, and, if you ask, the movement.
- **[Scene check](ferramentas/valida_cenas.py)**: checks the scene list before Blender: length of 3 to 6 s, identical shots in a row, and a missing close-up at the start.
- **[12 steps with ready-made requests (in Portuguese)](PROMPTS.md)**: brings the texts to copy and fill in, from the character sheet to the sound and the voice, with what to check at each step.
- **[Film Studio](estudio/index.html)**: opens a screen in your browser to keep sheets, scenes, first frames A and B, and clips, and to copy the requests.
- **[Motion and cut check](ferramentas/filme.py)**: puts frames from the mockup and the clip in the same image, and shows the end of one clip next to the start of the next.
- **[Assembly and sound](ferramentas/filme.py)**: joins the clips in the order of the list and mixes your soundtrack with your effects, at the volume and the second you marked.

**What comes with it**

- **[Example film in 4 scenes](exemplos/a-ponte/cenas.json)**: shows a scene list already filled in, with camera, dummies, and set, for your AI to follow the same format.
- **[Example mockup already built](prova/a-ponte)**: shows what comes out of Blender: the frames, the empty frames, the data for each scene, and the gray clips.
- **[Two images made from the mockup](prova/ia)**: shows the photo of a place and a first frame created by AI from the example's gray frames.
- **[List of limits (in Portuguese)](LIMITES.md)**: says what was tested and what was not, such as the clips in the video generator and the voice with the mouth in sync.
- **[17 automatic tests](testes/test_filme.py)**: checks on your computer whether the tools, the Film Studio, and the mockup work, without spending on a generator.

## The process, from start to finish

| # | step | command | who does it |
|---|---|---|---|
| 1 | sheet for each character (front, back, face), generate several and lock one | prompt 01 in `PROMPTS.md`, in the image generator | 🧠 you |
| 2 | write the scenes and the `cenas.json` | prompt 03 | 🧠 you + 🤖 Claude/Codex |
| 3 | check the cinema rules | `python3 ferramentas/valida_cenas.py cenas.json` | ⚙️ script |
| 4 | build the gray model and approve one frame per scene | `blender -b --factory-startup -P blender/maquete.py -- cenas.json maquete/ --escala 0.5` | ⚙️ script + 🧠 you |
| 5 | generate the gray clips (only after the OK) | the same command with `--clipes`, then `python3 ferramentas/filme.py clipe maquete/c1-clipe maquete/c1.mp4` | ⚙️ script |
| 6 | photo of each scene's location (empty frame → real place) | prompt 04, in the image generator | 🧠 you |
| 7 | starting frame of each scene, options A and B | prompt 05 | 🧠 you |
| 8 | clips: close-up from the model, action from the starting frame | prompts 06 and 07, in the video generator | 🧠 you |
| 9 | check motion and joins | `python3 ferramentas/filme.py tira …` and `… pontas …` | ⚙️ script + 🧠 you |
| 10 | assemble | `python3 ferramentas/filme.py junta lista.txt filme-sem-som.mp4` | ⚙️ script |
| 11 | sound: cue list and mix at −16 LUFS | prompt 10 + `python3 ferramentas/filme.py som filme-sem-som.mp4 deixas.json filme.mp4` | 🤖 Claude/Codex + ⚙️ script |
| 12 | your own voice and synced mouth (optional) | prompt 11 | 🧠 you |

All of this organized on one screen: `python3 estudio/servidor.py` and open http://127.0.0.1:4870

## Technical installation

### Prerequisites

- **Python 3** (already included on Mac and Linux; on Windows, python.org).
- **Blender** (free, blender.org). Tested here on 4.0.2; the script was also written for 5.x. Runs without a window and without a graphics card (Workbench engine).
- **ffmpeg** (free).
- **Claude Code or Codex**, to write the `cenas.json`, run the commands and the sound cues.
- An **image generator** that accepts a reference image and a **video generator** that accepts a starting image (examples: ChatGPT/Codex's image_gen; Kling or Seedance for video). These are paid separately and are outside the kit.

### Files

| file | what it is |
|---|---|
| `blender/maquete.py` | `cenas.json` → frame, empty frame, JSON sheet and gray clip of each scene |
| `exemplos/a-ponte/cenas.json` | example film: 4 scenes (a delivery woman and her dog flee the flood across the old bridge) |
| `ferramentas/valida_cenas.py` | cinema rules before Blender |
| `ferramentas/filme.py` | `clipe`, `tira`, `pontas`, `junta`, `som` |
| `metodo/metodo.json` | the 12 steps and the prompts (single source) |
| `PROMPTS.md` | the same 12 steps to read and copy (generated from the JSON) |
| `estudio/` | the Film Studio: `servidor.py` (standard library only, listens only on your computer) + `index.html` |
| `prova/` | the actual model of the example: frames, empty frames, sheets and `maquete-a-ponte.mp4` |
| `LIMITES.md` | what this kit does not do and what was not tested here |
| `testes/` | 17 tests |

### Quick test (1 minute)

```bash
python3 -m unittest discover -s testes
python3 ferramentas/valida_cenas.py exemplos/a-ponte/cenas.json
blender -b --factory-startup -P blender/maquete.py -- exemplos/a-ponte/cenas.json /tmp/maquete --escala 0.5
```

Measured here (Blender 4.0.2, CPU only): the 4 scenes of the example, with clips, in 57 s and under 0.5 GB of memory.

## Why the gray model

- **The camera stays yours.** The video generator invents an angle when it has no reference. The model fixes the lens, the height and where it looks.
- **The face doesn't change.** The sheet goes in every request; the starting frame joins sheet + place + camera in a single image.
- **Mistakes are cheap.** Fixing a camera in the model takes seconds and costs nothing; fixing it in a paid clip costs another clip.
- **Legless mannequin.** The generator copies every movement it sees: stiff legs in the model become stiff running in the film. That's why the mannequins only glide, and in big action the clip starts from the starting frame, without the model.

## Other INEMA film kits

| kit | when to use |
|---|---|
| [filme-blender-claude](https://github.com/inematds/filme-blender-claude) | the whole film comes out of Blender, in 3D, with no video generator |
| **maquete-vira-filme** (this one) | a film that looks like real footage: Blender only plans, the AI provides the look |

## License

MIT. The prompts, the code, the example and the proof are INEMA's.
