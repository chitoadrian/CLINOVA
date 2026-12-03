# CLINOVA

CLINOVA es un sistema académico de gestión clínica. Unidad Educativa Montepiedra, Diseño y Desarrollo Web, 3.º de Bachillerato, Grupo 3. La aplicación ofrece una Web publicada y una base Tauri para Windows y Linux.

**Web:** https://orange-seal-508462.hostingersite.com/  
**Repositorio:** https://github.com/chitoadrian/CLINOVA

**Estado del despliegue (03/12/2026):** la Web abre directamente el portal público. Allí el visitante ve los servicios, crea una cuenta de paciente y accede a sus citas. El personal entra con «Acceso del personal» en el encabezado. Si el navegador conserva recursos anteriores, recargar la página.

## Equipo y perfiles del sistema

| Integrante | Responsabilidad del proyecto | Vista y funciones en la aplicación |
|---|---|---|
| Jeshua Sánchez Alcívar | Coordinación, integración y DevOps | Administrador: supervisión, directorio, usuarios, agenda general en la nube, sincronización, informe de coordinación y directorio PDF. |
| Wilson Pinela | Base de datos, migraciones y autenticación; ahora Contabilidad | Contable: cargos, cobros, pagos, saldos, filtro de deudores, estado de cuenta por paciente y resumen PDF. No ve fichas clínicas ni usuarios. |
| Adrian Chito Vargas | Frontend de Enfermería | Enfermero: triage, Kardex, camas, ingresos y altas; agenda de Enfermería, resumen e informe PDF. |
| Matias Muñiz | Frontend de Fisioterapia | Fisioterapeuta: evaluaciones, planes, evolución y agenda de Fisioterapia; resumen, informe y rutina PDF. |

El **visitante** puede leer los servicios. El **paciente** crea una cuenta de correo en Supabase Auth, guarda su contacto y solicita, consulta o cancela sus propias citas online. El registro de paciente no crea un rol de personal. Una solicitud queda pendiente hasta que el área la confirme.

Las contraseñas actuales se entregan por un canal privado. No están en texto plano en el repositorio. El login local usa PBKDF2 con sal individual, 600 000 iteraciones, bloqueo tras cinco intentos y sesión temporal. Las opciones visibles y las operaciones locales comprueban el rol.

## Arquitectura real

```
React + TypeScript
  ├─ Web: IndexedDB + Service Worker (después de la primera carga)
  ├─ Windows/Linux: Tauri + SQLite (migraciones versionadas)
  └─ Sync Engine clínico: Supabase Auth → Edge Function clinova-api
                              → PostgreSQL, esquema clinova
  └─ Portal de pacientes: Supabase Auth → public.patient_portal_profiles
                                    → public.appointments (RLS)
```

La aplicación guarda primero en el dispositivo. El motor clínico envía una cola de cambios al reconectar, usa UUID y `op_id` para evitar duplicados y conserva versiones y conflictos. El proyecto Supabase real es **CLINOVA**, ID `gcsodpalqwwpsiodeeil`, región `sa-east-1`; su esquema `clinova` contiene `roles`, `members`, `invitations`, `records`, `revisions` y `receipts`, con RLS. La API está en `/functions/v1/clinova-api`. La clave del cliente es publicable; la clave de servicio permanece en el servidor.

**Límite actual:** los movimientos de Contabilidad se almacenan en IndexedDB/SQLite y aún no se envían a Supabase. Wilson ve los pacientes locales de ambas áreas en su dispositivo; la recepción de pacientes desde otro equipo requiere una conexión clínica existente y no está habilitada para el nuevo rol Contable. La Web offline funciona tras cargarse por primera vez con conexión, usando el mismo navegador y origen. Los PDFs de área y rutina se generan desde datos locales y deben revisarse antes de compartir.

Las **citas requieren internet**. El personal debe conectar su identidad cloud en Sincronización: Jeshua ve ambas áreas, Adrian solo Enfermería y Matias solo Fisioterapia. Wilson no tiene agenda. Una cita no crea automáticamente una ficha clínica. La migración `20261202_portal_pacientes_citas.sql` y la versión 9 de `clinova-api` se aplicaron en CLINOVA; la prueba de extremo a extremo con correo de paciente confirmado sigue siendo necesaria.

El perfil cloud existente de Wilson se cambió de Administrador a Contable en el proyecto CLINOVA. La migración está en `supabase/migrations/20261126_contable.sql`; no se modificaron otros proyectos Supabase.

## Funciones por área

- **Enfermería:** panel de triage prioritario, medicamentos pendientes e ingresos; accesos directos a signos/triage, Kardex y hospitalización; pacientes propios, camas, ingreso y alta; edición, baja lógica, resumen e informe PDF.
- **Fisioterapia:** panel de evaluaciones, planes activos y sesiones; accesos directos a evaluación, planes y evolución; goniometría, Daniels, dolor, rutinas y seguimiento; resumen, informe y rutina PDF.
- **Contabilidad:** cargos, cobros, pagos de la clínica, saldos, filtro “Solo con saldo”, corrección, baja lógica, resumen PDF y estado de cuenta por paciente. Registro académico local, sin facturas tributarias.
- **Coordinación:** estados por área, actividad filtrable, equipo y roles, directorio, alta y mantenimiento de usuarios, sincronización, informe PDF y directorio PDF. La navegación clínica directa no se ofrece al coordinador.
- **Citas:** la reserva del paciente queda Solicitada en Supabase. El personal autorizado puede Confirmar, marcar Atendida o Cancelar según su área. El paciente consulta y puede cancelar las suyas.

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

Las pruebas locales cubren migraciones, roles, CRUD, cola y conflictos simulados. No sustituyen una demostración con dos equipos conectados al Supabase real. La documentación de las cinco semanas, los manuales finales, los diagramas y el guion de las cuatro cuentas están en `docs/revision`. Las entregas anteriores se conservan como archivo histórico; para exponer se usa la revisión actual.

## Semana 5: defensa y entrega

La [guía de Semana 5](docs/revision/SEMANA_5_FINAL.pdf) separa lo preparado de la exposición todavía futura. El [pitch de diez minutos](docs/revision/PITCH_FINAL_CLINOVA.pdf) asigna una parte y una pantalla a cada integrante. Los [manuales Web](public/manuales/index.html), los PDF finales ([usuario](docs/revision/MANUAL_USUARIO_FINAL.pdf), [técnico](docs/revision/MANUAL_TECNICO_FINAL.pdf)) y la [guía de portal y citas](docs/revision/PORTAL_PACIENTES_Y_CITAS.pdf) describen las opciones actuales. El [diagrama de arquitectura](docs/revision/ARQUITECTURA_CLINOVA.pdf) distingue datos clínicos, citas y Contabilidad.

Para imprimir según la guía: [casos de uso](docs/revision/CASOS_DE_USO_ACTUALIZADOS.pdf), [DER clínico](docs/revision/DER_ACTUALIZADO_LOCAL_Y_SUPABASE.pdf), [DER complementario de citas](docs/revision/DER_PORTAL_CITAS.pdf), [DFD](docs/revision/DFD_MOTOR_SINCRONIZACION.pdf) y [secuencias](docs/revision/SECUENCIAS_CLINOVA.pdf). Llevar el [Gantt actualizado](docs/revision/GANTT_ACTUALIZADO_02_DIC.pdf) y los bocetos de `docs/04_Bocetos_Pantallas.pdf` como apoyo. Los diagramas clínicos anteriores representan el alcance previo al portal; el DER complementario documenta la ampliación.

La licencia del código es [MIT](LICENSE). GitHub Actions compiló Windows y Linux con el portal de pacientes y publicó los artefactos de la [ejecución de escritorio](https://github.com/chitoadrian/CLINOVA/actions/runs/47082216002). La etiqueta interna de los binarios sigue siendo 0.4.0. La compilación pasó, pero falta comprobar manualmente la instalación y ejecución en ambos sistemas. La demostración ante el profesor y la prueba cruzada entre grupos deben registrarse cuando sucedan.
