<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

# estilo-spot-comercial

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**.

Dirige un spot comercial con IA hasta la generación y te acompaña en cada paso. Versión 1.0.0, **100 % autocontenida** y lista para proyectos reales.

- Lo principal: un método de prompting para escribir, validar y corregir los prompts de un anuncio.
- Opcional, solo si quieres: crea la carpeta del proyecto (`brief/`, `assets/`, `imagenes/`, `videos/`) con una carpeta por vídeo.
- Ordena el brief y las referencias, y ayuda con el concepto y el guion si se lo pides.
- Te ayuda a elegir estilo, luz, color y el arco del anuncio.
- Te propone la cámara de cada plano con un catálogo de 23 planos y movimientos, explicado sin tecnicismos y marcando cuáles están probados.
- Monta la escaleta de planos y escribe los prompts de Seedance 2.5 con su propia guía (`references/sintaxis-seedance.md`) y su comprobador (`scripts/comprobar_prompt.py`), manteniendo los mismos bloques de estética en todos los planos.
- Nombra todo `NNN-dos-o-tres-palabras` con un número global, y cada prompt se llama como lo que genera.
- Genera con `ailab` solo con tu visto bueno y enseñando antes el coste.

Por defecto: vertical 9:16, de 20 a 40 s, para anuncios de Meta. El montaje lo haces tú.

Es totalmente independiente (no requiere ninguna otra skill de estilo). Opcionalmente, puedes combinarla con `refinar-prompt` para auditoría neutra profunda o reparación tras generar, y con `ailab` para generar.

Prueba a pedirle: "quiero un anuncio de 15 segundos de mi producto", "¿qué cámara uso para presentar a la modelo?" o "ordena estos planos en un arco".

```bash
python3 scripts/spot.py nuevo mi-marca-producto --ruta ~/Desktop
```
