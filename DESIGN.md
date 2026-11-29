# Design

## Color palette

- Background base: #0A1628 (navy profundo)
- Background alternate: #0d1e3d
- Background card: #0c1c35 (superficie de tarjetas sobre base o alternate)
- Background dark: #060e1e
- Blue: #0090D0 (Alpine blue)
- Pink: #E8006D (BWT pink)
- Gradient: linear-gradient(90deg, #0090D0, #E8006D)
- Border: #1e3a5f
- Border dim: #152c4a
- Text primary: #f0f4ff
- Text secondary: #94a3b8
- Text muted: #64748b
- WhatsApp green: #25d366

El gradiente es señal, no relleno: botón primario, regla del número de sección,
subrayado del remate del hero, barra de progreso y chip de "producto propio".
Nunca como fondo de superficies grandes ni detrás de texto largo.

## Typography

Display / headings: Barlow Semi Condensed, weight 800. Tracking -0.025em a -0.03em.
Hero: clamp(2.6rem, 5.6vw, 4.5rem), line-height 0.98.
Títulos de sección: clamp(2.4rem, 5.2vw, 3.75rem), line-height 1.05.
Body: Barlow, weight 400. Line-height 1.7. Max-width 52-58ch.
UI labels y eyebrows: Barlow o Barlow Semi Condensed, weight 600-700,
uppercase con tracking 0.13em-0.2em.
No gradient text. No color en body copy fuera de text-secondary.

## Spacing

Base unit: 8px. Scale: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 128.
Secciones: 7.5rem de padding vertical en desktop, 5.5rem en tablet.
Container: 1180px.

## Radius

6px para botones e inputs. 10px para tarjetas y capturas. 14px para
contenedores grandes (destacado, card de encuesta). Nada de pills,
salvo el chip de "producto propio" y el punto de estado.

## Motion

Duration: 200ms micro / 350ms transitions / 500ms page reveals.
Easing: ease-out-quart para entradas, ease-in para salidas.
transform + opacity únicamente. Nada de propiedades de layout.
Stagger: 60ms entre elementos secuenciales al entrar en viewport.
Hover de tarjeta: translateY(-4px) + borde azul + sombra. Nunca scale sobre
la tarjeta entera, solo sobre la captura interna (1.04 máximo).
Respetar prefers-reduced-motion: todas las animaciones apagadas.

## Components

**Section head.** Título display y bajada, nada más. Sin número de sección,
sin eyebrow, sin regla decorativa: el título solo alcanza para decir qué es
la sección, y su posición en la página ya la categoriza.

**Eyebrows.** Como máximo uno cada tres secciones, y hoy ese cupo lo gasta
entero el kicker del hero. Cualquier otra etiqueta va en caja baja, sin
tracking ancho: los micro-labels en versalitas repetidos son la firma más
reconocible de una página hecha por un modelo.

**Hero.** Como mucho cuatro elementos de texto: kicker, titular, bajada y
botones. La disponibilidad, el stack y cualquier dato de confianza van en la
banda de abajo, nunca adentro del hero. Titular de dos líneas como máximo,
bajada de hasta 20 palabras, botones visibles sin scrollear. Fondo de reglas
verticales técnicas (grilla de 6 columnas con máscara vertical), no orbs
difuminados; tinte radial al 10% como mucho. Avatar circular de 50-56px en
mobile, retrato de 320x410 con marco desplazado en desktop.

**Resumen.** Banda inmediatamente debajo del hero, sobre background dark:
una tira con el estado de disponibilidad y el stack, y abajo 4 cifras
separadas por reglas verticales. Label en caja baja arriba, número display
con `tabular-nums` abajo.

**Trabajos.** Un proyecto destacado en bloque de dos columnas (meta y capturas
superpuestas), después dos tarjetas en grilla y una tercera ancha con la
captura al costado. Tres tarjetas iguales en fila quedan prohibidas: es el
layout genérico por excelencia. Las tarjetas son link completo, con el CTA
pegado abajo (margin-top auto) para que terminen a la misma altura.

**Proceso.** Filas numeradas en dos columnas, separadas por regla superior.
No grilla de tarjetas con íconos. La numeración acá es contenido (son pasos
en orden), no decoración de sección.

**Sobre mí.** Apilado en vertical: título arriba, cuerpo debajo a 65ch como
máximo. Nada de "titular grande a la izquierda y párrafo chico a la derecha":
esa cabecera partida es relleno con forma de diseño.

**Formularios.** El error se dice con texto, en un bloque con `role="alert"`
arriba de los botones. Un shake solo no le sirve a nadie que use lector de
pantalla.

**Buttons.** Relleno sólido (gradiente) u outline. Radio 6px máximo.

**Cards.** Borde completo (#1e3a5f). Sin franjas de acento laterales.

**Nav.** Minimal, transparente → blur al scrollear. Link activo marcado con
scroll-spy (subrayado completo + aria-current).

## Imágenes

Todo en WebP. Capturas de proyecto a 1400px de ancho, quality 80.
Foto de perfil a 720px, quality 82. Siempre con width/height en el HTML
para reservar espacio, y loading="lazy" en todo lo que está abajo del fold.
El presupuesto de imágenes de la home es ~350 KB en total.

## Superficies

Sombras siempre tintadas con el azul del fondo (`rgba(2, 14, 34, …)`), nunca
negro puro. Capa de grano fija en `body::after`, `pointer-events: none`, al
3,5% de opacidad: va fija para que no se repinte al scrollear.

Escala de z-index, sin valores arbitrarios: `--z-grain: 60`, `--z-nav: 100`,
`--z-skip: 200`.

## Banned patterns

- Em-dash y en-dash en cualquier texto visible. Punto, coma o guion común
- Eyebrows que numeran la sección (`01`, `02 / Proceso`)
- Micro-labels en versalitas con tracking ancho repetidos sección a sección
- Tres tarjetas iguales en fila
- Cabecera partida (titular a la izquierda, párrafo chico a la derecha)
- Gradient text (background-clip: text)
- Orbs difuminados, glows y partículas de fondo
- Border-left/right accent strips en tarjetas
- Emoji como íconos (usar SVG inline, todos con `stroke-width="2"`)
- Inter / DM Sans / Space Grotesk (defaults de training data)
- PNG sin comprimir para capturas de pantalla
- `window.addEventListener('scroll')`. Usar IntersectionObserver
- z-index arbitrarios tipo `9999`
- Signos de exclamación en los mensajes de éxito
- Tiras de ciudad, hora o clima como decoración
- Indicadores de "scrolleá para seguir"
