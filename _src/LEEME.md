# Generador del blog de todoen1ia.com
Cada artículo es un archivo aN_slug.py con un dict A (slug, title, h1, desc, date, date_h, mins, lead, faq, body).
Para publicar uno nuevo: añadir a6_xxx.py y ejecutar desde esta carpeta:  OUT=.. python3 build.py
Eso regenera /blog/<slug>/index.html, /blog/index.html y /sitemap.xml en la raíz del repo.
Reglas de contenido: español, informativo, método de Ayoub; sin cifras de RPM ni promesas de ingresos; sin "Próximamente"; no nombrar proveedores de IA; enlazar a otros artículos y terminar con la CTA de TodoEn1 (la pone la plantilla).
