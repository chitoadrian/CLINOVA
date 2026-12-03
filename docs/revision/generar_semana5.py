"""Material final verificable para la defensa de CLINOVA."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfgen import canvas
from generar_revision_02_dic import build

ROOT = Path(__file__).resolve().parent

week5 = [
 ('h','Rúbrica de cierre y estado real'),
 ('p','La guía asigna 30 puntos a una exposición comercial de diez minutos, 25 al repositorio y README, 25 a los manuales Web/PDF finales y 20 a una demostración del sistema. La semana está planificada para el 7 al 10 de diciembre. Este documento prepara la entrega; la defensa y la demostración ante el profesor todavía no han ocurrido.'),
 ('table',(['Criterio','Preparado al 02/12','Evidencia y límite'],[
  ['Pitch de 10 minutos','Guion por integrante, orden de pantallas y propuesta de valor.','PDF PITCH_FINAL_CLINOVA; falta presentarlo.'],
  ['Repositorio y README','Código público, roles, arquitectura, instalación, pruebas y límites documentados.','GitHub: chitoadrian/CLINOVA; Hostinger sirve la Web y este PDF nuevos.'],
  ['Manuales finales','Manual de usuario y técnico en PDF, con versión Web y tabla de permisos.','Se entregan junto con los diagramas A3.'],
  ['Demo del sistema','Ruta de demostración preparada para cuatro cuentas, PDF y modo offline.','Las pruebas locales pasan; no hay acta de demostración final ni prueba cruzada firmada.']], [116,195,200])),
 ('h','Qué problema resuelve'),
 ('p','En una clínica pequeña, la información de atención, rehabilitación, coordinación y cobros suele quedar dispersa. CLINOVA reúne esos procesos en una interfaz por perfil. La ficha clínica se guarda primero en el equipo, lo que permite continuar tras perder la red; al reconectar, el motor clínico intenta intercambiar cambios autorizados con Supabase. Los movimientos financieros todavía son locales.'),
 ('h','Entregables que acompañan esta hoja'),
 ('b','Gantt de cinco semanas, casos de uso, DER local/cloud, DFD del motor y secuencias, todos con texto legible para impresión.'),
 ('b','Bocetos iniciales y logo CLINOVA; la interfaz actual evolucionó y no debe confundirse con los bocetos.'),
 ('b','Manual de cada perfil, manual técnico, arquitectura y guion de defensa. Repositorio y ZIP de Web compilada.'),
 ('b','GitHub Actions compiló Windows y Linux desde c328db6, que contiene esta documentación. Los archivos aún llevan la versión 0.4.0; no se ha verificado su instalación manual en ambos sistemas.'),
 ('h','Criterio de aceptación de la demo'),
 ('p','Cada estudiante entra con su propia cuenta, abre solo su espacio, crea o consulta un dato ficticio, lo recupera después de cambiar de pantalla y genera su PDF. Un ensayo offline clínico se confirma en el mismo navegador; la sincronización entre equipos solo se declara exitosa si el segundo equipo recibe realmente el dato desde Supabase.'),
 ('small','CLINOVA es un proyecto académico. No se debe usar para decisiones médicas ni emitir con él documentos tributarios. El día indicado por una captura anterior es inconsistente con el calendario de 2026; confirmar con el profesor la cita exacta.')
]

pitch = [
 ('h','Antes de entrar al aula'),
 ('p','Abrir la Web actualizada o la compilación local y tener cuatro cuentas listas. Usar solo pacientes ficticios. Dejar los PDF de Gantt y diagramas abiertos. Probar el proyector, la conexión y la descarga de un PDF. Si Hostinger todavía muestra una versión antigua, demostrar desde la compilación local; no presentarla como nueva.'),
 ('table',(['Minuto','Persona y pantalla','Qué decir y hacer'],[
  ['0:00–1:30','Jeshua · portada, Gantt','“Somos el Grupo 3. Clinova organiza la clínica Sanpichito.” Presenta integrantes, roles, logo y el problema de trabajar con datos dispersos. Señala el alcance Web/Windows/Linux y las cinco semanas.'],
  ['1:30–3:00','Jeshua · Coordinación','Entra. Muestra estados por área, actividad filtrable y equipo. Abre Usuarios y directorio. Descarga el PDF de coordinación. Aclara que coordina, pero no registra tratamientos.'],
  ['3:00–4:30','Wilson · Contabilidad','Cierra sesión y entra. Enseña cargos, cobros, gastos, saldo y pacientes con deuda. Genera un estado de cuenta PDF. Explica que diseñó la base y autenticación y que su interfaz actual solo lleva contabilidad local.'],
  ['4:30–6:15','Adrian · Enfermería','Entra. Selecciona un paciente ficticio, registra signos/triage, muestra Kardex y cama/ingreso, y exporta informe. Señala la validación y que solo ve su área.'],
  ['6:15–8:00','Matias · Fisioterapia','Entra. Muestra evaluación con grados/Daniels, plan de rutina y evolución. Descarga el PDF de rutina; explica la comparación de sesiones.'],
  ['8:00–9:15','Jeshua y Wilson · arquitectura','Abren DER, DFD y secuencias. Explican IndexedDB/SQLite local, cola clínica, API segura y PostgreSQL/Supabase. Si hay conexión cloud real, enseñan un ACK y recepción; si no, muestran pendiente sin afirmar una sincronización lograda.'],
  ['9:15–10:00','Equipo · cierre','Jeshua abre README y manuales, resume lo construido y menciona con claridad límites: Contabilidad local, instaladores ligados a su compilación y pruebas entre equipos pendientes de acta.']], [65,141,305])),
 ('page',None),
 ('h','Preguntas probables y respuestas breves'),
 ('b','¿Por qué cada cuenta es distinta? Los menús y las operaciones de datos siguen el rol: administración, dinero, Enfermería o Fisioterapia.'),
 ('b','¿Qué sucede sin internet? La Web ya cargada y el escritorio guardan localmente. El dato clínico queda pendiente hasta conectar cuenta cloud y recuperar red.'),
 ('b','¿Qué base de datos usan? IndexedDB en Web; SQLite en escritorio; PostgreSQL de Supabase como intercambio clínico autorizado.'),
 ('b','¿Windows necesita C++? C++ Build Tools y Windows SDK son herramientas de compilación de Tauri; la interfaz se hizo con React/TypeScript y la capa nativa con Rust.'),
 ('b','¿Se sincronizan cobros? Todavía no. Los movimientos de Wilson quedan en el dispositivo; no se debe mostrar un cobro como si hubiera llegado a otro equipo.'),
 ('h','Frases de transición entre integrantes'),
 ('b','Jeshua a Wilson: “Ya vimos cómo coordinamos al equipo. Ahora Wilson mostrará cómo se registra el dinero, sin mezclarlo con las fichas clínicas.”'),
 ('b','Wilson a Adrian: “Los cobros quedan relacionados con el paciente. Adrian enseñará el proceso clínico de Enfermería, que pertenece solo a su cuenta.”'),
 ('b','Adrian a Matias: “Una atención de Enfermería tiene sus propios registros. Matias mostrará la evaluación y rehabilitación, con otro flujo de trabajo.”'),
 ('b','Matias a Jeshua: “La rutina se puede exportar. Para cerrar, Jeshua explicará dónde se guardan los datos y qué se sincroniza.”'),
 ('h','Documentos a tener abiertos'),
 ('p','Gantt actualizado para las fechas y responsables; casos de uso para mostrar los cuatro perfiles actuales; DER para las relaciones locales y el esquema de intercambio; DFD para la cola; secuencias para el guardado; arquitectura para explicar Web, escritorio y Supabase. El pitch no sustituye una demostración con datos reales de ensayo.'),
 ('h','Plan de contingencia'),
 ('p','Si falla la red, demostrar guardado local y estado Pendiente. Si el navegador público está desactualizado, abrir npm run preview desde el ZIP Web o el proyecto compilado. Si un usuario no entra, usar otra cuenta solo para su propio rol y no compartir contraseñas en un PDF público. Registrar el fallo y no inventar resultados.')
]

user_manual = [
 ('h','1. Acceso y pantalla inicial'),
 ('p','Abre CLINOVA. Escribe el usuario y la contraseña privada, pulsa “Ingresar a CLINOVA” y comprueba que en la barra lateral aparezcan tu nombre y perfil. La cuenta local tiene bloqueo temporal tras cinco errores. El botón de tema alterna claro y oscuro; el icono de salida cierra la sesión. No dejes abierta una sesión compartida.'),
 ('table',(['Cuenta','Menú autorizado','No puede hacer'],[
  ['Jeshua / Administrador','Coordinación, Pacientes, Usuarios, Sincronización','Registrar triage, Kardex, terapia o cobros.'],
  ['Wilson / Contable','Contabilidad y Pacientes con datos mínimos','Ver signos, tratamientos, usuarios o sincronización clínica.'],
  ['Adrian / Enfermero','Mi área, Enfermería, Sincronización','Editar fisioterapia, cobros o cuentas.'],
  ['Matias / Fisioterapeuta','Mi área, Fisioterapia, Sincronización','Editar Enfermería, cobros o cuentas.']], [116,189,206])),
 ('h','2. Jeshua: coordinación'),
 ('b','En Coordinación revisa pacientes y registros por área, estados y actividad local. Usa el filtro por área para aclarar quién trabaja cada proceso.'),
 ('b','En Usuarios crea una cuenta ficticia, asigna rol, cambia su estado de acceso y revisa la lista. La contraseña se introduce en el formulario y no aparece en el directorio.'),
 ('b','En Pacientes busca, crea, edita o da de baja una ficha general. El botón “Exportar directorio PDF” descarga un listado local.'),
 ('b','En Sincronización revisa conexión cloud, pendientes, errores y conflictos. Antes de afirmar que otro equipo recibió algo, confirma la ficha desde el otro equipo.'),
 ('h','3. Wilson: contabilidad'),
 ('b','En Contabilidad pulsa Nuevo cargo, selecciona un paciente y registra concepto, monto, forma de pago y fecha. Registra un cobro parcial o total sin superar el saldo.'),
 ('b','Registrar pago guarda un gasto de la clínica; no se vincula a una intervención clínica. Puedes buscar, filtrar, corregir o dar de baja movimientos.'),
 ('b','En Pacientes filtra por área y activa “Solo con saldo”. Descarga “Estado de cuenta PDF” para un paciente o “Exportar resumen PDF” para los movimientos.'),
 ('p','Los importes y saldos son un registro académico local. No se envían a Supabase ni generan facturas tributarias.'),
 ('page',None),
 ('h','4. Adrian: Enfermería'),
 ('b','En Mi área revisa triage prioritario, medicamentos pendientes e ingresos activos. Usa los accesos directos para abrir cada proceso.'),
 ('b','En Enfermería usa “Registrar / editar pacientes” para crear una ficha ficticia del área. Selecciónala antes de registrar una atención.'),
 ('b','En Signos y triage registra temperatura, pulso, presión, saturación y prioridad manual. El programa valida rangos; la prioridad no sustituye criterio profesional.'),
 ('b','En Kardex anota medicamento, dosis, vía, frecuencia y estado. Puedes corregir o dar de baja una entrada conservando historial.'),
 ('b','En Hospitalización crea una cama, asigna un ingreso y registra alta. Una cama ocupada no puede asignarse otra vez. “Exportar informe PDF” resume la ficha local del paciente.'),
 ('h','5. Matias: Fisioterapia'),
 ('b','En Mi área revisa evaluaciones, planes activos y sesiones. Registra o selecciona un paciente ficticio de Fisioterapia.'),
 ('b','En Evaluación biomecánica guarda región, movimiento, lateralidad, grados, fuerza Daniels, dolor y valoración.'),
 ('b','En Planes y rutinas indica objetivo, ejercicios, frecuencia, fechas y estado. Usa el icono PDF del plan para entregar una rutina individual.'),
 ('b','En Evolución vincula el plan y anota la sesión, grados, Daniels, dolor y observaciones. La banda compara primera y última sesión registrada.'),
 ('b','El informe del paciente y el resumen del área se generan desde datos del dispositivo actual.'),
 ('h','6. Trabajo sin red y exportaciones'),
 ('p','La Web necesita una primera carga con internet en el mismo navegador y origen. Después, los datos se guardan localmente. La sincronización clínica solo se completa si la cuenta cloud está conectada, existe permiso, vuelve internet y el servidor confirma la operación. Pendiente y Error no significan pérdida local. Si hay conflicto, revisa ambas versiones. Antes de compartir un PDF, verifica que solo contenga datos ficticios o autorizados.'),
 ('small','Manual de la versión de código del 02/12/2026. Para cambiar de dispositivo, no basta con copiar la URL: los datos locales son distintos en cada instalación.')
]

tech_manual = [
 ('h','1. Componentes y responsabilidades'),
 ('table',(['Componente','Implementación','Persistencia'],[
  ['Interfaz','React 19, TypeScript, Vite y CSS. Una aplicación con navegación por rol.','Estado visible; no almacena registros por sí sola.'],
  ['Web local','IndexedDB, stores versionados y Service Worker tras primera carga.','Pacientes, usuarios, clínica, finanzas y cola en el origen del navegador.'],
  ['Escritorio','Tauri 2, Rust y SQLite con migraciones 001–007.','Archivo SQLite de la instalación Windows/Linux.'],
  ['Nube clínica','Supabase Auth, Edge Function clinova-api y PostgreSQL.','Esquema clinova con roles, members, records, revisions, receipts e invitations.'],
  ['PDF','jsPDF en src/pdf-export.ts.','Se genera desde datos locales; no se sube automáticamente.']], [106,247,158])),
 ('h','2. Estructura de datos'),
 ('p','El modelo local relaciona roles y usuarios, credenciales, pacientes, atenciones y registros específicos. Enfermería añade signos, triage, medicamentos, camas e ingresos; Fisioterapia añade evaluación, planes y evolución. Las migraciones incluyen claves, restricciones, versiones e índices. El DER impreso distingue el esquema local normalizado del esquema documental de intercambio de Supabase.'),
 ('h','3. Autenticación y permisos'),
 ('p','El login local verifica PBKDF2-SHA256 con sal individual y 600 000 iteraciones, limita intentos y caduca sesión. La navegación se filtra por rol, y las operaciones de la capa de datos vuelven a comprobar ese rol. Supabase Auth es otra sesión: conectarse localmente no asegura conexión cloud. La clave publicable del cliente no es una clave de servicio. La Edge Function verifica identidad y rol antes de intercambiar datos.'),
 ('page',None),
 ('h','4. Flujo offline-first y conflictos'),
 ('b','Una escritura clínica se valida y guarda en IndexedDB/SQLite junto con su operación pendiente.'),
 ('b','Con red y sesión cloud válida, sync-engine.ts envía lotes a la Edge Function. op_id identifica la operación para evitar aplicarla dos veces; la revisión base detecta cambios concurrentes.'),
 ('b','El servidor responde con acuses y cambios posteriores al cursor. El cliente aplica los cambios y conserva versiones conflictivas para resolverlas.'),
 ('b','Los estados visibles son pendiente, sincronizando, completado y error. El estado de red por sí solo no confirma sincronización.'),
 ('p','El rol Contable se añadió después. Sus cargos, cobros y gastos se guardan solo en la base local. Wilson no inicia el Sync Engine clínico y no puede usar la nube como prueba de intercambio financiero.'),
 ('h','5. Reproducción del proyecto'),
 ('p','Clona https://github.com/chitoadrian/CLINOVA, ejecuta npm ci, npm test, python tests/test_sqlite.py y npm run build. Para desarrollo Web usa npm run dev; para escritorio, npm run desktop:build con Rust, Tauri y dependencias nativas del sistema. En Windows, C++ Build Tools y Windows SDK sirven para compilar; el programa no está escrito en C++.'),
 ('h','6. Pruebas y evidencia'),
 ('p','Las pruebas automatizadas actuales comprueban permisos, CRUD, migraciones, cola, conflictos simulados y un lote local de 500 fichas con fake-indexeddb. No miden PostgreSQL real ni equivalen a prueba cruzada de otro grupo. Una prueba entre dos equipos requiere capturas de ambos, hora, usuario y confirmación de recepción. GitHub Actions compiló los instaladores de esta entrega desde c328db6; su etiqueta interna sigue siendo 0.4.0 y aún falta comprobar su instalación manual.'),
 ('h','7. Archivos principales'),
 ('table',(['Ruta','Función'],[
  ['src/App.tsx','Navegación y permisos visibles por rol.'],
  ['src/components/ClinicalModule.tsx','Registro clínico y exportación de rutina/informe.'],
  ['src/components/FinanceModule.tsx','Cargos, cobros, gastos y estados de cuenta.'],
  ['src/core/web.ts / src-tauri/src/clinic.rs','Persistencia y permisos Web / escritorio.'],
  ['src/sync-engine.ts / supabase/','Cliente de sincronización y servidor clínico.']], [224,287])),
 ('small','Proyecto Supabase CLINOVA: gcsodpalqwwpsiodeeil. La Web pública debe verificarse tras publicar una nueva compilación. Nunca incluir claves de servicio, contraseñas privadas ni datos reales de pacientes en un ZIP público.')
]

def architecture():
    target=ROOT/'ARQUITECTURA_CLINOVA.pdf'
    w,h=landscape(A3)
    c=canvas.Canvas(str(target),pagesize=(w,h))
    navy=colors.HexColor('#101820'); ink=colors.HexColor('#15384a'); teal=colors.HexColor('#087c8c'); pale=colors.HexColor('#eaf4f6'); line=colors.HexColor('#9ec4cb')
    c.setFillColor(navy);c.rect(0,h-83,w,83,stroke=0,fill=1)
    c.setFillColor(colors.white);c.setFont('Helvetica-Bold',24);c.drawString(56,h-49,'CLINOVA  |  Arquitectura real')
    c.setFont('Helvetica',10);c.drawRightString(w-56,h-45,'Clínica Sanpichito · Grupo 3 · 02/12/2026')
    def box(x,y,bw,bh,title,lines,accent=teal):
        c.setFillColor(colors.white);c.setStrokeColor(line);c.roundRect(x,y,bw,bh,12,stroke=1,fill=1)
        c.setFillColor(accent);c.roundRect(x,y+bh-37,bw,37,12,stroke=0,fill=1);c.rect(x,y+bh-37,bw,19,stroke=0,fill=1)
        c.setFillColor(colors.white);c.setFont('Helvetica-Bold',14);c.drawString(x+15,y+bh-25,title)
        c.setFillColor(ink);c.setFont('Helvetica',10)
        for i,t in enumerate(lines):c.drawString(x+15,y+bh-57-19*i,t)
    def arrow(x1,y1,x2,y2,label):
        c.setStrokeColor(teal);c.setLineWidth(2);c.line(x1,y1,x2,y2)
        import math
        a=math.atan2(y2-y1,x2-x1)
        p=c.beginPath();p.moveTo(x2,y2);p.lineTo(x2-11*math.cos(a-.45),y2-11*math.sin(a-.45));p.lineTo(x2-11*math.cos(a+.45),y2-11*math.sin(a+.45));p.close()
        c.setFillColor(teal);c.drawPath(p,stroke=0,fill=1)
        c.setFont('Helvetica',9);c.drawCentredString((x1+x2)/2,(y1+y2)/2+9,label)
    c.setFillColor(pale);c.rect(0,0,w,h-83,stroke=0,fill=1)
    box(54,335,240,164,'Perfiles React + TypeScript',['Jeshua: coordinación y usuarios','Wilson: contabilidad local','Adrian: enfermería','Matias: fisioterapia'])
    box(349,443,238,135,'Web / IndexedDB',['Datos del navegador y origen','Service Worker tras primera carga','PDF desde datos locales'])
    box(349,275,238,135,'Windows y Linux / Tauri',['Rust + SQLite local','Migraciones 001–007','PDF desde datos locales'])
    box(645,335,232,164,'Motor clínico offline-first',['Cola de operaciones y UUID','Sesión cloud autorizada','Reintento al recuperar red','ACK, cursor y conflictos'])
    box(936,335,195,164,'Supabase CLINOVA',['Auth + Edge Function','PostgreSQL / clinova','RLS, records, revisions','receipts e invitations'])
    arrow(294,420,349,500,'Web');arrow(294,398,349,340,'Escritorio')
    arrow(587,500,645,442,'Clínica');arrow(587,340,645,386,'Clínica')
    arrow(877,417,936,417,'API segura')
    c.setFillColor(ink);c.setFont('Helvetica-Bold',13);c.drawString(54,245,'Límites que se deben explicar')
    c.setFont('Helvetica',11)
    for i,t in enumerate(['Los movimientos contables de Wilson no se sincronizan con Supabase.',
                          'Cada dispositivo conserva su propia base local; la nube clínica requiere identidad y permiso.',
                          'Sin una confirmación del servidor y recepción en otro equipo, un cambio sigue pendiente.']):
        c.drawString(65,218-i*24,'• '+t)
    c.setStrokeColor(line);c.line(54,66,w-54,66);c.setFont('Helvetica',9);c.setFillColor(ink)
    c.drawString(54,49,'Diagrama de arquitectura para defensa comercial y técnica · No representa un servidor financiero cloud.')
    c.save()
    return target

if __name__=='__main__':
    build('SEMANA_5_FINAL.pdf','Semana 5 · Entrega y defensa','Rúbrica, evidencia disponible y demostración preparada sin marcar como realizadas actividades futuras.',week5)
    build('PITCH_FINAL_CLINOVA.pdf','Defensa de CLINOVA · 10 minutos','Guion natural con cuatro voces, pantallas concretas y respuestas a preguntas del profesor.',pitch)
    build('MANUAL_USUARIO_FINAL.pdf','Manual final de usuario','Operaciones, permisos, exportaciones y trabajo sin conexión de cada cuenta.',user_manual)
    build('MANUAL_TECNICO_FINAL.pdf','Manual técnico final','Arquitectura, modelo de datos, seguridad, sincronización, compilación y pruebas verificables.',tech_manual)
    print(architecture())
