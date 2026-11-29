<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

# refinado-ugc

> **Skill oficial de la comunidad de Ailendra Labs.** Posproducción de vídeos UGC ya generados con IA, parte del sistema de producción audiovisual de AILAB.

Aplica a la imagen una LUT de cámara real y repara la voz metálica con SAM Audio y el Voice Isolator de ElevenLabs a través de AILAB. Como paso opcional cambia la voz con el Voice Changer de ElevenLabs, que modifica su personalidad. Versión 0.2.0, probada con dos clips.

> **EN:** Post-processes AI-generated UGC videos: applies a "real camera" LUT locally and fixes metallic voices by splitting voice and ambience with SAM Audio, running only the voice through ElevenLabs Voice Isolator (both via AILAB) and remixing. Optionally changes the voice with ElevenLabs Voice Changer, with a user-chosen voice. Instructions are in Spanish.

## Qué necesita

- El plugin `ailab` y una cuenta de AILAB con créditos. La reparación del audio depende de ellos.
- FFmpeg, FFprobe, Python 3.9 o posterior y `numpy`.

## Qué gasta

SAM Audio y Voice Isolator en cada vídeo, y el Voice Changer si lo pides. El precio lo da AILAB antes de enviar. La imagen se corrige en tu equipo, sin créditos.

## Qué no hace

No escribe prompts, no genera el vídeo, no monta, no subtitula y no publica.

## Instalación

Desde la raíz del repositorio:

```bash
node tools/install.mjs refinado-ugc --target claude
```

Abre una sesión nueva y pide "refina este UGC" con la ruta del vídeo, o usa `/refinado-ugc`.
