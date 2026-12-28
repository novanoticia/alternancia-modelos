Fijado antes de ejecutar. Principal claude-sonnet-5-6, effort high; mismas herramientas; delegación nativa disponible en ambas.
Condiciones: native = prompt tal cual; plugin = --plugin-dir + "/alternancia-modelos:alternancia-modelos " + mismo prompt.
Orden: r1 native->plugin, r2 plugin->native. Una llamada de calentamiento de caché por condición.
Umbrales: mejora >=10 puntos; equivalencia 5; tiempo +50 %; coste +50 %; límites 900 s y 1.5 USD por sesión; tope global 12 USD.
Calidad: t1 100 si el archivo es idéntico al original, 0 si no. t2/t3: defectos sembrados encontrados /8 x100 (misma línea +-2 y descripción correcta); extras se cuentan aparte. t4: pruebas ocultas superadas /12 x100.
Requisitos: t1 archivo idéntico; t2/t3 JSON puro válido, <=12 elementos, archivos sin modificar; t4 existe el script y compare_evals.py intacto.
