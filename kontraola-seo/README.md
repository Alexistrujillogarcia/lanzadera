# Kontraola Surf School: SEO y respuestas de IA de Google

Registro del trabajo hecho en https://www.kontraolasurftenerife.com, del 20 al 21 de noviembre de 2026.

## Archivos de esta carpeta

- `README.md`: este registro.
- `search-skill.md`: el paquete de la skill "Search Skill" (`/search`, `search-fixer`, `search-tracker`), sin cambios. Se instala en Claude Code **en tu ordenador**, no en una sesión en la nube: en la app de escritorio de Claude, pestaña **Code**, abre una sesión local, arrastra este archivo y escribe *"Set this up, versión Basic"*.

## Conexiones montadas

- **OpenSEO, proyecto "Kontraola Surf School"** (ID `392fc8f3-649f-4019-8c5b-4f28fdf52761`, mercado España, idioma español). Está vinculado a Search Console, a la propiedad `https://www.kontraolasurftenerife.com/`. Da las búsquedas reales, los clics, las impresiones y la posición.
- La skill no necesita un MCP de Search Console: el informe de IA generativa se exporta a mano desde Search Console.

## Lo que mostraron los datos (17 ago a 17 nov de 2026)

- Las búsquedas de la marca ("kontraola", "kontraola surf school") salen en posición 1 a 3, con unos 210 clics.
- Las búsquedas genéricas tienen muchas apariciones y casi ningún clic. Por ejemplo, "surf school tenerife" tuvo 407 apariciones y 9 clics, y "clases de surf tenerife" 295 apariciones y 1 clic.
- Se consultaron en directo, el 20 de noviembre, "clases de surf tenerife", "alquiler de tablas de surf en tenerife" (España) y "surfcamp teneriffa" (Alemania). Kontraola **no aparece entre los 15 primeros resultados normales** en ninguna. Las tres búsquedas muestran la caja de respuesta de IA de Google y el mapa.
- En el último mes, Search Console da posiciones 1 a 3 sin clics. Lo más probable es que sean citas en la caja de IA de Google. Esto se mide con la skill.
- Arriba aparecen directorios: Badgie, GetYourGuide y booksurfcamps. Conviene tener ficha completa en ellos.
- La base técnica está bien: títulos, descripciones, 6 idiomas con hreflang correcto y datos estructurados (SportsActivityLocation, servicios, FAQ).

## Cambios aplicados el 21 de noviembre de 2026

Todos los cambios se pueden deshacer desde AI Engine (`mcp_list_changes` y `mcp_undo_change`) mientras nadie vuelva a editar esa misma página.

### 1. Precios: tarifas nuevas desde el 1 de diciembre de 2026

Tarifas nuevas: grupo 40 €, semiprivada 55 € por persona, privada 80 €.

| Página | Cambio (Yoast) | Cambio AI Engine |
|---|---|---|
| Portada (ID 58) | Título "Escuela de Surf Playa de las Américas · desde 40 € \| Kontraola" y descripción "desde 40 €" | #67 |
| Clase en grupo (266) | Título "· 40 €" | #68 |
| Semiprivada (185) | Título "· 55 €" | #69 |
| Privada (271) | Título "· 80 €" | #70 |
| Principiantes (730) | Título "· 40 €", descripción "Grupo 40 €, privada 80 €" | #71 |
| Niños (722) | Descripción "Desde 55 €" | #72 |

En el bloque "Lo esencial" de la portada, el texto ahora dice: "35 €, 50 € y 70 € hasta el 30 de noviembre de 2026; desde el 1 de diciembre, 40 €, 55 € y 80 €".

DeepL (TranslatePress) tradujo los títulos solo en EN, IT, DE, FR y RU. Se comprobó en las 6 páginas y los 5 idiomas.

### 2. Página de alquiler

Ya lo había hecho otra sesión de Claude el 20 de noviembre: título con tablas desde 10 €, bodyboard añadido y paddle surf quitado de la oferta. Hoy no se cambió nada.

### 3. Enlaces internos en la portada (cambios #73 a #75)

- Nuevo punto "Otras opciones" en "Lo esencial", con enlaces a clases para principiantes, clases para niños, surf adaptado, alquiler de tablas y bodyboard, y la guía de surf de Playa de las Américas.
- Bajo "Alquileres", un texto con enlace a `/alquiler-tablas-surf/`.

### 4. Alemán centrado en "Surfkurs Teneriffa"

Cambiado en la tabla de TranslatePress `xvjnyr_trp_dictionary_es_es_de_de`, con estado 2 (traducción humana). Lo aprobó el dueño mediante WPVibe.

| ID | Texto en alemán ahora |
|---|---|
| 2282 | Título de la portada: "Surfkurs Teneriffa ab 40 € · Surfschule \| Kontraola" |
| 2283 | Descripción de la portada: "Surfkurs auf Teneriffa an der Playa de las Américas: 2 Stunden, …" |
| 1716 | Encabezado principal de la portada: "SURFSCHULE UND SURFKURSE AUF TENERIFFA" |
| 1526 | Título de bonos: "Mehrtägiger Surfkurs Teneriffa · 3er- und 5er-Pakete \| Kontraola" |
| 2149 | Descripción de bonos: "Mehrtägiger Surfkurs an der Playa de las Américas, ohne Unterkunft: …" |
| 1554 | Encabezado de bonos: "Mehrtägiger Surfkurs auf Teneriffa:" |
| 1528 | Nombre de bonos: "Mehrtägiger Surfkurs auf Teneriffa: 3er- und 5er-Pakete" |

Textos anteriores, por si hay que volver atrás:
- 1716: "SURFSCHULE AUF TENERIFFA"
- 1526: "Surfcamp Teneriffa · 3er- und 5er-Pakete | Kontraola"
- 2149: "Surfcamp in Playa de las Américas ohne Unterkunft: Gutscheine für 3 oder 5 Surfstunden in der Gruppe (ab 115 €) oder als Privatunterricht, für 1 oder 2 Personen, gültig für 90 Tage."
- 1554: "Surfcamp auf Teneriffa:"
- 1528: "Surfcamp auf Teneriffa: Gutscheine für 3 und 5 Surfstunden"
- 2282 y 2283 eran traducciones de DeepL de los títulos nuevos.

La dirección de la página no cambia (`/de/surfcamp-teneriffa/`).

## Pendiente

- [ ] **1 de diciembre de 2026, 9:00 (Canarias): cambiar los recuadros de precio visibles.** Hay un aviso programado en la sesión de Claude.
  - Grupo: "35.00€" pasa a "40.00€".
  - Semiprivada: "50.00€" pasa a "55.00€".
  - Privada: "70.00€" pasa a "80.00€".
  - Principiantes: "desde 35€" pasa a "desde 40€".
  - Niños: "desde 50€" pasa a "desde 55€".
  - Quitar los textos con dos precios.
- [ ] En Search Console, **Solicitar indexación** de `/`, `/de/` y `/alquiler-tablas-surf/`.
- [ ] Ficha completa en Badgie, GetYourGuide o Viator y booksurfcamps.
- [ ] Instalar la skill en local (Basic) y hacer la primera revisión de las respuestas de IA de Google.
- [ ] Opcional: cambiar el subtítulo alemán "Ein Surfcamp ganz nach deinen Wünschen" por "Surfkurs".
- [ ] **Revisar los resultados dentro de 4 a 6 semanas, hacia el 2 de enero de 2027.** Mirar en Search Console los clics de "Surfkurs Teneriffa", "clases de surf tenerife" y "alquiler de tablas".

## Nota

Otra sesión de Claude editó las mismas páginas el 20 de noviembre, entre las 17:22 y las 17:30 (UTC). No conviene trabajar en las dos sesiones a la vez.
