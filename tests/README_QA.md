# Pruebas de Semana 4

Ejecutar desde `proyecto/`, sin usar datos reales:

```sh
npm ci
npm test
python tests/test_sqlite.py
npm run build
```

`qa.test.ts` usa el servicio real con `fake-indexeddb`: 500 fichas, escrituras concurrentes, fallo de cuota, transacciones, lotes y ACK repetidos. Los tiempos son de Node, no del navegador ni del servidor.

El ensayo de navegador del 17/11 se conserva en `version_anterior/browser-qa.mjs` como evidencia histórica. Su interfaz y sus roles corresponden a una revisión previa: Wilson figuraba como Administrador. No debe ejecutarse como prueba de la versión actual, donde Wilson tiene el rol Contable.

Las pruebas automáticas actuales verifican almacenamiento local, permisos, sincronización simulada y compilación. No prueban el servicio real de Supabase ni la publicación en Hostinger. La revisión entre grupos requiere usar la ficha incluida en la entrega y registrar sus resultados reales.
