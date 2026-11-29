<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

# Estilo espontáneo-viral (Seedance 2.5)

**Skill oficial de la comunidad de Ailendra Labs.** Versión 1.1.0.

Crea y refina prompts de Seedance 2.5 en estilo espontáneo-viral: una escena cotidiana que parece grabada a mano por un testigo con móvil, sin cámara profesional. Recibe una idea, un prompt (incluido el borrador del Video Prompter), un vídeo de referencia, imágenes o audio. Comprueba el estilo (10 rasgos y 10 trampas propias), propone arreglos, pregunta y entrega el prompt con la arquitectura de Seedance 2.5 validado por `scripts/comprobar_prompt.py`.

## Funciona con cualquier caso de uso, mejor con AILAB

- **Cualquier caso de uso.** La skill es texto y método: sirve para preparar y revisar prompts de vídeo con IA en cualquier plataforma que admita Seedance 2.5, con o sin cuenta de AILAB.
- **Mucho mejor con AILAB.** El formato de salida y las comprobaciones (límites de materiales, modos del modelo, parámetros) están calibrados para Seedance 2.5 en AILAB. Con la skill `ailab` instalada, además, puedes comprobar el modo del modelo y generar desde el mismo agente.

## Es autocontenida

Todo lo que necesita está dentro de esta carpeta: la maestra y las guías en `references/`. No depende de archivos externos ni de otras skills. Las demás skills de la comunidad (`ailab`, `refinar-prompt`, `estilo-espontaneo-viral`, `estilo-amateur-ccd`, `estilo-ugc`) son opcionales y se citan solo como complemento.

## Instalación

**Claude Code**

```bash
mkdir -p ~/.claude/skills
cp -R estilo-espontaneo-viral ~/.claude/skills/
```

Reinicia la sesión e invócala con `/estilo-espontaneo-viral`.

**Claude (aplicación web o de escritorio)**

Sube `estilo-espontaneo-viral.zip` en la sección de Skills de los ajustes. El zip contiene la carpeta con `SKILL.md` en su raíz.

**Otros agentes**

`SKILL.md` y los archivos de `references/` son Markdown normal. Si tu herramienta no soporta skills, pega `SKILL.md` como instrucciones y deja que lea `references/` cuando lo necesite.

## Contenido

```text
estilo-espontaneo-viral/
├── SKILL.md
├── README.md
├── package.json
├── assets/AILL.png
├── pruebas/                 borradores reales para regresión
├── scripts/
│   ├── comprobar_prompt.py  comprobación mecánica (--style espontaneo)
│   └── medir_audio.py       medición de audio en local
└── references/
    ├── maestra.md           reglas, 10 rasgos, 10 trampas propias, plantilla y casos
    ├── guia-seedance-2-5.md
    ├── ejemplos-seedance-2-5.md
    ├── cinelabs.md
    ├── camera-movement.md
    ├── actinglabs.md
    └── ugc.md
```

## Lo que no hace

No audita prompts neutros ni repara vídeos fallidos tras generar (usa `refinar-prompt`), no hace estética CCD ni UGC (`estilo-amateur-ccd`, `estilo-ugc`), no hace cine ni spots (`estilo-cinematografico`, `estilo-spot-comercial`), no escribe guion y no envía nada a AILAB.

## Idioma

Las instrucciones están en español y responde en el idioma del usuario. Los prompts de salida van en inglés, con el diálogo en su idioma original (castellano de España si no se indica otra variedad).
