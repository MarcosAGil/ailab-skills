<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

# Refinar prompt (auditoría crítica y reparación de Seedance 2.5)

**Skill oficial de la comunidad de Ailendra Labs.** Versión 1.1.0.

Centraliza la **auditoría previa** y la **reparación post-generación** para cualquier prompt de Seedance 2.5 (cine, spot comercial, UGC, compacta CCD o espontáneo-viral), sin imponer ni cambiar su estética.

## Modos

- **Modo Auditar (antes de generar):** ejecuta `scripts/comprobar_prompt.py`, pasa los 9 ejes más `references/deslices-borrador-ia.md` (Q1-Q15), entrega el informe con una propuesta por hallazgo y solo devuelve el prompt refinado cuando el usuario pide lanzarlo.
- **Modo Reparar (después de generar):** cuando una generación sale mal, usa `references/reparacion.md` para localizar síntoma y causa, aplicar el cambio mínimo protegiendo lo que salió bien y entregar el prompt completo con `Cambio:`.

## Es autocontenida

Todo lo que necesita está dentro de esta carpeta (`references/` y `scripts/`). No depende de archivos externos ni de otras skills.

## Contenido

```text
refinar-prompt/
├── SKILL.md
├── README.md
├── package.json
├── assets/AILL.png
├── pruebas/                     prompts de regresión
├── scripts/
│   ├── comprobar_prompt.py      linter mecánico con --style neutro|cine|spot|ugc|ccd|espontaneo
│   └── medir_audio.py           medición local de duración, silencios y palabras
└── references/
    ├── maestra.md
    ├── reparacion.md            protocolo de cambio mínimo y síntomas post-generación
    ├── deslices-borrador-ia.md  comprobaciones Q1-Q15 de borradores y referencias
    ├── guia-seedance-2-5.md
    ├── ejemplos-seedance-2-5.md
    ├── cinelabs.md
    ├── camera-movement.md
    └── actinglabs.md
```

## Lo que no hace

No escribe guiones ni crea prompts desde cero (para eso están `estilo-ugc`, `estilo-cinematografico`, `estilo-spot-comercial`, `estilo-amateur-ccd` y `estilo-espontaneo-viral`), no cambia la estética de un prompt ni envía nada a AILAB.

## Idioma

Las instrucciones están en español y responde en el idioma del usuario. Los prompts de salida van en inglés, con el diálogo en su idioma original (castellano de España si no se indica otra variedad).
