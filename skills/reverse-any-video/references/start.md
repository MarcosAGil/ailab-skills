# Cómo se abre un reverse

## Requisitos

- Node.js, FFmpeg y la skill `hyperframes`. Todo lo de medir, comparar y renderizar es local y no necesita cuenta de HeyGen.
- Si `npx hyperframes measure --help` no existe, la CLI es antigua: usa `npx -y hyperframes@latest <comando>` durante toda la sesión y dilo en una línea.
- Para generar: la skill `ailab` (o `ailab-v2` si la cuenta ya está en AILAB V2) con sesión iniciada. Solo hace falta si hay algo que generar.

## Primero, tres datos

1. ¿El vídeo es suyo o tiene permiso para usarlo? Sin eso no se reconstruye.
2. ¿Qué quiere cambiar? Copia fiel, o la misma estructura con su marca, su producto o su personaje.
3. Si sale gente: quién aparece en la versión nueva (ver `people.md`).

Pregunta solo lo que falte. Si ya lo ha dicho, no se repite.

## Qué se le dice

En su idioma, breve y sin nombres de archivo ni de comandos. Por ejemplo:

> Voy a estudiar el vídeo fotograma a fotograma y a rehacer cada capa como un proyecto que puedes editar. Lo que no se pueda hacer con código lo generaría con AILAB; antes te enseño cuánto cuesta.

No prometas un tiempo de entrega: depende de la longitud y de cuánto haya que generar. Un vídeo largo se trabaja por secciones; di cuántas.

## Sin créditos o sin sesión

La sesión la inicia la persona en su terminal (`login` de AILAB); nunca se pide el token en el chat. Si AILAB responde saldo insuficiente, enseña la URL de recarga que imprime la CLI, sigue con las capas de código y retoma después.
