# JJ Meow Studios

Web estática bilingüe del estudio, publicada mediante GitHub Pages en https://jjmeowstudios.com.

## Estructura

- `/` y `/en/` — Portada en inglés.
- `/es/` — Portada en español.
- `/es/juegos/` y `/en/games/` — Catálogo de juegos.
- `/es/apps/` y `/en/apps/` — Catálogo de aplicaciones.
- `/{es,en}/brainbloq/` y `/{es,en}/xtrivo/` — Fichas de producto.

## Editar la web

La portada y los catálogos se generan desde `scripts/build-studio.py`. Edita sus textos y plantillas y ejecuta desde la raíz

```sh
python3 scripts/build-studio.py
```

Las fichas de producto están en sus respectivos directorios. Tras editar Xtrivo, actualiza sus metadatos en `scripts/update-product-seo.py` y ejecuta el script. Las imágenes y estilos compartidos están en `site-assets/`. Los recursos originales de BrainBloq y la política publicitaria se conservan en el repositorio.

## SEO y búsqueda generativa

Cada página tiene título, descripción, URL canónica y enlaces de idioma. La portada y los catálogos incluyen datos estructurados de organización y listas de productos. Las fichas describen funciones reales y contienen datos estructurados de la aplicación. `sitemap.xml` y `robots.txt` facilitan el rastreo.

El dominio está definido en `CNAME` y en `BASE` de los scripts. Si cambia, actualiza también las URL canónicas, referencias de datos estructurados, metadatos sociales, sitemap y robots. Registra el dominio en Google Search Console y Bing Webmaster Tools y envía el sitemap. La indexación y las citas de asistentes dependen de cada buscador.

## Publicación

GitHub Pages sirve los archivos estáticos desde la rama configurada en el repositorio. Revisa las páginas en ambos idiomas antes de subir cambios. Mantén `app-ads.txt` publicado en la raíz.
