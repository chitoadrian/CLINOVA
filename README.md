# CLINOVA

Sistema académico de gestión para la Clínica Sanpichito. Unidad Educativa Montepiedra, Diseño y Desarrollo Web, 3.º de Bachillerato, Grupo 3. La aplicación ofrece una Web publicada y una base Tauri para Windows y Linux.

**Web:** https://orange-seal-508462.hostingersite.com/  
**Repositorio:** https://github.com/chitoadrian/CLINOVA

**Estado del despliegue (02/12/2026):** el hosting aún servía una compilación anterior. Para revisar estas mejoras, usa el código del repositorio o el ZIP Web actualizado; comprueba el hash de los recursos publicados antes de presentar el enlace como versión nueva.

## Equipo y perfiles del sistema

| Integrante | Responsabilidad del proyecto | Vista y funciones en la aplicación |
|---|---|---|
| Jeshua Sánchez Alcívar | Coordinación, integración y DevOps | Administrador: supervisión de equipo y estados, actividad filtrable por área, directorio, usuarios, sincronización, informe de coordinación y directorio PDF. |
| Wilson Pinela | Base de datos, migraciones y autenticación; ahora Contabilidad | Contable: cargos, cobros, pagos, saldos, filtro de deudores, estado de cuenta por paciente y resumen PDF. No ve fichas clínicas ni usuarios. |
| Adrian Chito Vargas | Frontend de Enfermería | Enfermero: triage prioritario, Kardex pendiente, ocupación e ingresos; accesos directos a cada proceso, resumen e informe PDF. |
| Matias Muñiz | Frontend de Fisioterapia | Fisioterapeuta: evaluaciones, planes activos, sesiones de evolución; accesos directos, resumen, informe y rutina individual PDF. |

Las contraseñas actuales se entregan por un canal privado. No están en texto plano en el repositorio. El login local usa PBKDF2 con sal individual, 600 000 iteraciones, bloqueo tras cinco intentos y sesión temporal. Las opciones visibles y las operaciones locales comprueban el rol.

## Arquitectura real

```
React + TypeScript
  ├─ Web: IndexedDB + Service Worker (después de la primera carga)
  ├─ Windows/Linux: Tauri + SQLite (migraciones versionadas)
  └─ Sync Engine clínico: Supabase Auth → Edge Function clinova-api
                              → PostgreSQL, esquema clinova
```

La aplicación guarda primero en el dispositivo. El motor clínico envía una cola de cambios al reconectar, usa UUID y `op_id` para evitar duplicados y conserva versiones y conflictos. El proyecto Supabase real es **CLINOVA**, ID `gcsodpalqwwpsiodeeil`, región `sa-east-1`; su esquema `clinova` contiene `roles`, `members`, `invitations`, `records`, `revisions` y `receipts`, con RLS. La API está en `/functions/v1/clinova-api`. La clave del cliente es publicable; la clave de servicio permanece en el servidor.

**Límite actual:** los movimientos de Contabilidad se almacenan en IndexedDB/SQLite y aún no se envían a Supabase. Wilson ve los pacientes locales de ambas áreas en su dispositivo; la recepción de pacientes desde otro equipo requiere una conexión clínica existente y no está habilitada para el nuevo rol Contable. La Web offline funciona tras cargarse por primera vez con conexión, usando el mismo navegador y origen. Los PDFs de área y rutina se generan desde datos locales y deben revisarse antes de compartir.

El perfil cloud existente de Wilson se cambió de Administrador a Contable en el proyecto CLINOVA. La migración está en `supabase/migrations/20261126_contable.sql`; no se modificaron otros proyectos Supabase.

## Funciones por área

- **Enfermería:** panel de triage prioritario, medicamentos pendientes e ingresos; accesos directos a signos/triage, Kardex y hospitalización; pacientes propios, camas, ingreso y alta; edición, baja lógica, resumen e informe PDF.
- **Fisioterapia:** panel de evaluaciones, planes activos y sesiones; accesos directos a evaluación, planes y evolución; goniometría, Daniels, dolor, rutinas y seguimiento; resumen, informe y rutina PDF.
- **Contabilidad:** cargos, cobros, pagos de la clínica, saldos, filtro “Solo con saldo”, corrección, baja lógica, resumen PDF y estado de cuenta por paciente. Registro académico local, sin facturas tributarias.
- **Coordinación:** estados por área, actividad filtrable, equipo y roles, directorio, alta y mantenimiento de usuarios, sincronización, informe PDF y directorio PDF. La navegación clínica directa no se ofrece al coordinador.

## Ejecutar

Requiere Node.js 22.12+ y npm. En la carpeta del proyecto:

```sh
npm ci
npm run dev
```

Abrir http://127.0.0.1:1420/. Para generar Web:

```sh
npm run build
npm run preview -- --port 4174
```

Para escritorio se requiere Rust y las herramientas nativas de Tauri. En Windows se necesitan Microsoft C++ Build Tools y Windows SDK **para compilar**, aunque CLINOVA no está programada en C++: la interfaz usa React/TypeScript y la parte nativa de Tauri usa Rust. El código está en `src-tauri`; `npm run desktop:build` genera paquetes según el sistema operativo. Un instalador contiene solo el código del commit con que fue compilado; los binarios anteriores no incluyen automáticamente cambios posteriores.

## Comprobaciones y documentos

```sh
npm test
python tests/test_sqlite.py
npm run build
```

Las pruebas locales cubren migraciones, roles, CRUD, cola y conflictos simulados. No sustituyen una demostración con dos equipos conectados al Supabase real. La documentación revisada de Semanas 1–4, manuales de usuario y técnico, diagramas y guion de las cuatro cuentas se encuentran en `docs/revision`. Las entregas anteriores se conservan como archivo histórico; para exponer se usa la revisión actual.
