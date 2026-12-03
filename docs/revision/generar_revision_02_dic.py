"""Documentación verificable de las cuatro semanas y de los cuatro perfiles."""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT=Path(__file__).resolve().parent
pdfmetrics.registerFont(TTFont('Arial',r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold',r'C:\Windows\Fonts\arialbd.ttf'))
BLACK=colors.HexColor('#101820'); INK=colors.HexColor('#15384a'); TEAL=colors.HexColor('#087c8c')
MUTED=colors.HexColor('#536c79'); PALE=colors.HexColor('#f0f6f7'); RULE=colors.HexColor('#c5d8de')
S=getSampleStyleSheet()
S.add(ParagraphStyle(name='TitleC',fontName='Arial-Bold',fontSize=22,leading=26,textColor=INK,spaceAfter=8))
S.add(ParagraphStyle(name='LeadC',fontName='Arial',fontSize=10.4,leading=15.5,textColor=MUTED,spaceAfter=11))
S.add(ParagraphStyle(name='H1C',fontName='Arial-Bold',fontSize=13.3,leading=18,textColor=INK,spaceBefore=16,spaceAfter=10))
S.add(ParagraphStyle(name='H2C',fontName='Arial-Bold',fontSize=10.6,leading=14,textColor=TEAL,spaceBefore=10,spaceAfter=7))
S.add(ParagraphStyle(name='BodyC',fontName='Arial',fontSize=9.5,leading=14.3,textColor=INK,spaceAfter=7))
S.add(ParagraphStyle(name='BulletC',fontName='Arial',fontSize=9.3,leading=13.7,textColor=INK,leftIndent=15,firstLineIndent=-9,spaceAfter=4))
S.add(ParagraphStyle(name='SmallC',fontName='Arial',fontSize=8,leading=11.3,textColor=MUTED,spaceAfter=5))
S.add(ParagraphStyle(name='CellC',fontName='Arial',fontSize=8.6,leading=12,textColor=INK))
S.add(ParagraphStyle(name='HeadC',fontName='Arial-Bold',fontSize=8.5,leading=11.4,textColor=colors.white))

def P(value,style='BodyC'):
    return Paragraph(escape(value).replace('\n','<br/>'),S[style])

def T(headers,rows,widths):
    data=[[P(v,'HeadC') for v in headers]]+[[P(str(v),'CellC') for v in row] for row in rows]
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),BLACK),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),('GRID',(0,0),(-1,-1),.5,RULE),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    return t

def deco(c,doc):
    c.saveState();w,h=A4
    c.setFillColor(BLACK);c.rect(0,h-13,w,13,fill=1,stroke=0)
    c.setStrokeColor(RULE);c.line(42,40,w-42,40)
    c.setFillColor(MUTED);c.setFont('Arial',7.6)
    c.drawString(42,27,'CLINOVA  ·  Clínica Sanpichito  ·  Grupo 3  ·  Revisión 02/12/2026')
    c.drawRightString(w-42,27,str(doc.page));c.restoreState()

def build(filename,title,lead,parts):
    flow=[Spacer(1,8),P(title,'TitleC'),P(lead,'LeadC')]
    for kind,value in parts:
        if kind=='h':flow.append(P(value,'H1C'))
        elif kind=='s':flow.append(P(value,'H2C'))
        elif kind=='p':flow.append(P(value))
        elif kind=='b':flow.append(P('• '+value,'BulletC'))
        elif kind=='small':flow.append(P(value,'SmallC'))
        elif kind=='table':flow.append(T(*value))
        elif kind=='page':flow.append(PageBreak())
        flow.append(Spacer(1,2))
    target=OUT/filename
    SimpleDocTemplate(str(target),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=28,bottomMargin=53,title=title,author='Equipo CLINOVA').build(flow,onFirstPage=deco,onLaterPages=deco)
    print(target)

week1=[
 ('h','Qué pide la Semana 1'),
 ('p','La guía del profesor evalúa Gantt y roles (25), casos de uso impresos (25), base multiplataforma Web/Windows/Linux (30) y repositorio público (20). La captura compartida agrega para la revisión una presentación de integrantes y líder, nombre e identidad visual y bocetos de las pantallas iniciales.'),
 ('table',(['Entregable','Qué se enseña','Evidencia'],[
  ['Equipo y roles','Jeshua dirige integración y DevOps; Wilson desarrolla datos y autenticación; Adrian construye Enfermería; Matias construye Fisioterapia.','Esta hoja, Gantt y repositorio.'],
  ['Identidad','CLINOVA es el nombre del sistema de la Clínica Sanpichito. El logo entregado por el equipo aparece en acceso y navegación.','Pantalla de login y bocetos.'],
  ['Casos de uso','Actores Administrador, Enfermero y Fisioterapeuta de la rúbrica original. El diagrama vigente agrega Contable como ampliación posterior.','Casos de uso A3 impreso.'],
  ['Base técnica','React + TypeScript; Web con IndexedDB; escritorio con Tauri y SQLite. La sincronización clínica se añadió en semanas posteriores.','Código, README y ejecución local.']], [105,275,131])),
 ('h','Arquitectura y alcance inicial'),
 ('p','La interfaz React sirve a los tres destinos. En navegador, IndexedDB conserva los registros del origen Web. En escritorio, Tauri conecta la misma interfaz con SQLite. Cada cuenta inicia sesión localmente y recibe una navegación según su rol. El repositorio público está en github.com/chitoadrian/CLINOVA.'),
 ('s','Pantallas iniciales y bocetos'),
 ('b','Acceso: logo, usuario, contraseña, opción de visibilidad y modo claro/oscuro.'),
 ('b','Coordinación: resumen por área, cuentas y directorio; Enfermería: signos, triage, Kardex, camas; Fisioterapia: evaluación, planes y evolución.'),
 ('b','Los bocetos originales se conservan en docs de Semana 1. La interfaz actual evolucionó: incluye Contabilidad como decisión posterior.'),
 ('h','Cómo explicarlo en diez minutos'),
 ('p','Jeshua abre el Gantt y presenta al equipo. Wilson explica por qué la Web y el escritorio guardan datos localmente. Adrian y Matias muestran la separación de las áreas y sus bocetos. Luego se abre el UML impreso y se recorre actor por actor. Para cerrar, se muestra el repositorio y el README.'),
 ('small','Fecha: la guía fija revisiones los jueves; la captura dice “jueves 5 de diciembre”, pero el 05/12/2026 es sábado. Confirmen el día exacto con el profesor. El Gantt conserva el período solicitado: 12/11 a 10/12/2026.')
]

week2=[
 ('h','Rúbrica y demostración'),
 ('p','La guía evalúa DER impreso (30), SQLite/IndexedDB y migraciones (30), autenticación local segura (20) y seguimiento del Gantt (20). Para presentarla, lleven el DER A3 y el Gantt; el proyecto y sus pruebas pueden mostrarse en pantalla.'),
 ('table',(['Capa','Implementación comprobable','Límite'],[
  ['Web','IndexedDB guarda roles, usuarios, credenciales, pacientes, atenciones y documentos clínicos.','Los datos son del navegador y origen usados.'],
  ['Windows/Linux','SQLite aplica migraciones numeradas 001–007, con PK, FK, UNIQUE, CHECK e índices.','El archivo SQLite es local a la instalación.'],
  ['Cloud posterior','Supabase/PostgreSQL usa el esquema clinova y API de intercambio clínico.','No sustituye la base local ni guarda contraseñas locales.']], [98,230,183])),
 ('h','Modelo relacional de la clínica'),
 ('p','roles 1:N users; users 1:1 credentials. patients 1:N encounters; users 1:N encounters como autor. Cada atención de Enfermería puede tener signos vitales y triage 1:1. La evaluación biomecánica se vincula 1:1 a su atención y al plan inicial. medications 1:N medication_orders. clinical_items conserva Kardex, camas, ingresos, rutinas y evolución con UUID y referencias. financial_entries es una ampliación posterior para Wilson.'),
 ('p','Las bajas son lógicas mediante deleted_at; version permite rechazar ediciones obsoletas. Los límites de edad, presión, goniometría, Daniels y fechas están validados. El DER nuevo distingue las tablas normalizadas locales del esquema documental cloud.'),
 ('h','Autenticación y separación de permisos'),
 ('p','Cada contraseña local se transforma mediante PBKDF2-SHA256 con sal individual y 600 000 iteraciones. Hay bloqueo temporal tras cinco fallos y caducidad de sesión. Jeshua administra usuarios; Adrian y Matias solo trabajan pacientes y registros de su área; Wilson registra contabilidad y consulta nombre, área y saldo, sin abrir fichas clínicas. Estas restricciones también se comprueban en la capa de datos.'),
 ('s','Secuencia de prueba'),
 ('b','Abrir el DER e identificar PK/FK en roles → users → credentials y patients → encounters → datos clínicos.'),
 ('b','Entrar con una cuenta de área; crear un paciente ficticio, cerrar sesión, entrar de nuevo y comprobar que permanece.'),
 ('b','Desconectar internet después de cargar la Web, abrir una ficha que ya estaba local y registrar un dato. Repetir en escritorio para demostrar SQLite.'),
 ('b','Entrar como otra área y mostrar que no puede editar la ficha ajena. Jeshua abre Usuarios; Wilson no tiene esa opción.'),
 ('small','Supabase existe en el sistema actual, pero la evidencia principal de la Semana 2 es la persistencia y autenticación local. No incluir contraseñas en impresos públicos.')
]

week3=[
 ('h','Rúbrica: cuatro puntos de 25'),
 ('p','La Semana 3 solicita DFD impreso del Sync Engine, Enfermería funcional, Fisioterapia funcional y demostración en vivo offline-online. El DFD tiene contexto y nivel 1; separa dispositivo, cola, API y PostgreSQL.'),
 ('table',(['Perfil','Operaciones implementadas','PDF'],[
  ['Adrian / Enfermería','Pacientes propios; signos vitales; triage manual; Kardex con estados; camas e ingresos/altas; edición y baja lógica.','Resumen del área e informe de paciente.'],
  ['Matias / Fisioterapia','Pacientes propios; evaluación biomecánica, goniometría y Daniels; planes, rutinas y sesiones de evolución.','Resumen, informe de paciente y rutina individual.'],
  ['Wilson / Backend','Cola local, UUID/op_id, revisiones, cursor, recepción y archivo de conflictos. Su interfaz actual es Contabilidad, agregada después.','DFD y documentación técnica.']], [100,283,128])),
 ('h','Flujo de sincronización que usa el código'),
 ('b','1. Una escritura clínica valida rol y área; guarda dato y operación pendiente en una misma transacción local.'),
 ('b','2. Al detectar red, se inicia la sesión cloud correspondiente; una Edge Function autentica, verifica rol y recibe lotes.'),
 ('b','3. PostgreSQL del proyecto CLINOVA guarda records, revisions y receipts. El op_id evita aplicar dos veces la misma operación; el cursor guía la recepción.'),
 ('b','4. Si la revisión cambió, se conservan la versión local y la del servidor para elegir. La interfaz muestra pendiente, sincronizando, completado o error.'),
 ('p','Proyecto Supabase: gcsodpalqwwpsiodeeil. El esquema clinova contiene roles, members, invitations, records, revisions y receipts; RLS está habilitado. La API está en /functions/v1/clinova-api. Las cuentas cloud y locales son capas separadas; la clave de servicio no pertenece al cliente.'),
 ('h','Demostración y límite honesto'),
 ('p','Para el ensayo: cargar la página con internet, desconectar, guardar un paciente y una atención de cada área en sus cuentas, verificar que siguen visibles localmente, reconectar y esperar confirmación en Sincronización. Después consultar desde otro perfil o dispositivo autorizado. Los movimientos contables de Wilson son locales y no participan de este flujo.'),
 ('small','El código y las pruebas automatizadas cubren cola, ACK repetidos y conflictos simulados. La demostración real entre equipos conectados al proyecto Supabase todavía requiere evidencia ante el profesor; no la presenten como completada sin ejecutarla.')
]

week4=[
 ('h','Qué exige la guía'),
 ('p','Diagramas de secuencia impresos (20), estrés y prueba cruzada entre equipos (30), borradores de manual web y PDF (30), y ejecutables Windows/Linux (20). La entrega revisada incluye dos secuencias: acceso local y guardado/sincronización.'),
 ('table',(['Elemento','Estado comprobable al 02/12/2026','Qué mostrar'],[
  ['Prueba de carga local','El test automatizado crea 500 fichas en fake-indexeddb, verifica UUID y cola, simula fallo de cuota y ACK repetidos.','Resultados de npm test; no equivale a carga del servidor.'],
  ['Prueba cruzada','No existe un acta de validación de otro grupo en el proyecto.','Solicitar firma o constancia real antes de marcarla hecha.'],
  ['Manuales','Borradores web y PDF de usuario y técnico, revisados para roles actuales.','Abrir manuales desde el proyecto y PDF.'],
  ['Windows y Linux','Hay ZIP de binarios generados por CI.','Abrir ZIP y, si es posible, instalar/ejecutar; la instalación nativa aún debe verificarse.']], [97,284,130])),
 ('h','Secuencias: qué explica cada una'),
 ('p','Acceso: persona → pantalla de login → servicio local → credenciales; se comprueba PBKDF2, bloqueo y rol antes de mostrar el menú. Guardado: profesional → formulario → base local y cola → Supabase; la operación viaja al reconectar, vuelve la confirmación o el conflicto y se actualiza la interfaz.'),
 ('h','Recorrido de calidad para exponer'),
 ('b','Crear un dato ficticio de Enfermería, editarlo y exportarlo. Repetir con una rutina y evolución de Fisioterapia.'),
 ('b','En Contabilidad, registrar cargo y cobro de un paciente, filtrar saldos y exportar estado de cuenta. Explicar que permanece local.'),
 ('b','En Administración, mostrar equipo, cuentas activas, actividad por área, directorio y PDF de coordinación.'),
 ('b','Abrir un caso sin red y observar Pendiente; reconectar y explicar la diferencia entre confirmación real y simulación local.'),
 ('small','Los binarios corresponden al commit de su compilación. Después de esta revisión se publicó la Web final en Hostinger y se verificó el PDF de Semana 5; GitHub Actions también compiló Windows y Linux desde c328db6. La instalación nativa y la prueba cruzada aún requieren evidencia práctica.')
]

roles=[
 ('Jeshua Sánchez Alcívar · Administrador',[
  ('h','Su parte en el proyecto y en la aplicación'),('p','Coordina la integración, el repositorio, la compilación y el seguimiento. En Clinova su menú es Coordinación, Pacientes, Usuarios y Sincronización. No registra triage ni tratamientos; esas tareas pertenecen a los profesionales.'),
  ('s','Demostración paso a paso'),('b','1. Entrar con la cuenta de Jeshua y señalar el nombre y rol visibles en la barra lateral.'),('b','2. Abrir Coordinación: leer pacientes por área, estados, equipo activo y actividad clínica reciente local.'),('b','3. Filtrar la actividad por Enfermería o Fisioterapia; explicar que es un resumen, sin valores clínicos.'),('b','4. Abrir Pacientes para consultar el directorio de ambas áreas; exportar el directorio PDF.'),('b','5. Abrir Usuarios: crear una cuenta ficticia, asignar rol, desactivar/reactivar y mostrar que la contraseña se captura sin verse.'),('b','6. Abrir Sincronización: señalar pendientes, último intercambio y conflictos; exportar el informe de coordinación PDF.'),
  ('s','Frase natural'),('p','“Yo coordino el acceso y el estado general. Veo cuántos pacientes hay en cada área y si el equipo está trabajando, pero los procedimientos clínicos los registran Adrian y Matias.”'),
  ('s','Si el profesor pregunta'),('p','¿En qué se diferencia de Wilson? Jeshua administra cuentas, consulta el estado de sincronización y supervisa ambas áreas. Wilson solo maneja los movimientos de dinero y saldos. El informe de Jeshua resume datos locales; no certifica que la nube esté al día.')]),
 ('Wilson Pinela · Contable',[
  ('h','Su parte en el proyecto y en la aplicación'),('p','Desarrolló la base de datos, migraciones y autenticación. Por decisión posterior del equipo, su cuenta actual es Contable. Su menú muestra Contabilidad y Pacientes para cobros; no tiene Usuarios, Enfermería, Fisioterapia ni Sincronización clínica.'),
  ('s','Demostración paso a paso'),('b','1. Entrar como Wilson y mostrar los cuatro totales: cargos, cobros, saldo pendiente y pagos de la clínica.'),('b','2. Crear un cargo para un paciente ficticio, indicar concepto y monto, guardar; después registrar un cobro del mismo paciente.'),('b','3. Registrar un gasto de la clínica. Filtrar movimientos por tipo, buscar y corregir uno si se necesita.'),('b','4. Abrir Pacientes: filtrar por área o “Solo con saldo”; descargar el estado de cuenta PDF del paciente.'),('b','5. Exportar el resumen contable PDF y cerrar sesión.'),
  ('s','Frase natural y límite'),('p','“Mi cuenta se centra en dinero: cargos, cobros, gastos y saldos. Veo el nombre y área del paciente para asociar pagos, pero no sus signos ni sus tratamientos. Estos movimientos aún se guardan solo en este equipo; el PDF no es factura tributaria.”'),
  ('s','Si el profesor pregunta'),('p','El saldo se calcula como cargos menos cobros de cada paciente. Los gastos de la clínica se muestran aparte. Wilson diseñó la persistencia y autenticación durante el proyecto, pero la interfaz que demuestra ahora es Contabilidad. Los cobros no se comparten entre dispositivos todavía.')]),
 ('Adrian Chito Vargas · Enfermero',[
  ('h','Su parte en el proyecto y en la aplicación'),('p','Implementa y demuestra Enfermería. Su menú contiene Mi área, Enfermería y Sincronización. Sus pacientes y registros son de Enfermería; no administra usuarios, contabilidad ni fisioterapia.'),
  ('s','Demostración paso a paso'),('b','1. Entrar como Adrian; mostrar indicadores de pacientes, triage prioritario, medicaciones pendientes e ingresos activos.'),('b','2. Usar un acceso directo hacia Signos y triage. Crear/abrir un paciente ficticio y registrar temperatura, pulso, presión, saturación y prioridad manual.'),('b','3. Abrir Kardex, registrar medicamento, dosis, vía, frecuencia y estado pendiente/administrado/omitido.'),('b','4. Abrir Hospitalización: crear cama, registrar ingreso y luego alta; explicar el control de ocupación.'),('b','5. Exportar resumen del área e informe PDF del paciente. Abrir Sincronización si hay datos pendientes.'),
  ('s','Frase natural'),('p','“Mi módulo registra la atención de Enfermería y la ocupación de camas. El triage se elige manualmente; el programa valida los datos y conserva el historial, pero no toma decisiones médicas.”'),
  ('s','Si el profesor pregunta'),('p','Una cama ocupada no se asigna otra vez; antes de retirarla o ponerla en mantenimiento se registra el alta. El Kardex separa Pendiente, Administrado y Omitido. El PDF del paciente reúne los registros de su área guardados en el dispositivo; no sustituye una historia clínica oficial.')]),
 ('Matias Muñiz · Fisioterapeuta',[
  ('h','Su parte en el proyecto y en la aplicación'),('p','Implementa y demuestra Fisioterapia. Su menú contiene Mi área, Fisioterapia y Sincronización. Sus pacientes y registros son de Fisioterapia; no administra usuarios, contabilidad ni Enfermería.'),
  ('s','Demostración paso a paso'),('b','1. Entrar como Matias; mostrar evaluaciones, planes activos, sesiones de evolución y accesos directos.'),('b','2. Crear/abrir paciente ficticio. En Evaluación biomecánica registrar región, lateralidad, movimiento, grados, Daniels, dolor y valoración.'),('b','3. En Planes y rutinas indicar objetivo, ejercicios, frecuencia, fechas y estado; guardar y exportar la rutina individual PDF.'),('b','4. En Evolución vincular el plan, registrar sesión, dolor, grados, Daniels y notas; explicar la comparación de primera y última sesión.'),('b','5. Exportar resumen del área e informe PDF del paciente; revisar Sincronización.'),
  ('s','Frase natural'),('p','“Yo documento movilidad, fuerza y evolución. La rutina queda vinculada al paciente y puedo imprimirla aparte. La cuenta de Enfermería no ve ni edita este proceso.”'),
  ('s','Si el profesor pregunta'),('p','La goniometría guarda grados entre 0 y 360, Daniels registra fuerza de 0 a 5 y el dolor se anota de 0 a 10. La evolución se vincula a un plan del mismo paciente. El PDF de rutina contiene solo el plan elegido; el informe del paciente recoge el historial local del área.')])
]

user_manual=[
 ('h','Acceso y navegación'),('p','Entra con tu usuario y contraseña vigentes. El menú muestra solo las secciones de tu perfil. El botón de sol/luna cambia el tema; Cerrar sesión termina la sesión local. La primera carga Web necesita internet para instalar los recursos offline en ese navegador.'),
 ('table',(['Cuenta','Menú principal','Documento que puede exportar'],[
  ['Jeshua · Administrador','Coordinación, Pacientes, Usuarios, Sincronización','Directorio e informe de coordinación.'],
  ['Wilson · Contable','Contabilidad, Pacientes','Resumen contable y estado de cuenta por paciente.'],
  ['Adrian · Enfermero','Mi área, Enfermería, Sincronización','Resumen de área e informe de paciente.'],
  ['Matias · Fisioterapeuta','Mi área, Fisioterapia, Sincronización','Resumen de área, informe y rutina individual.']], [105,214,192])),
 ('h','Administrador'),('p','En Coordinación consulta estados y equipo; filtra la actividad por área. En Usuarios crea cuentas, asigna rol y cambia acceso. En Pacientes organiza fichas de ambas áreas. Sincronización muestra pendientes y conflictos. No registra procedimientos de Enfermería o Fisioterapia.'),
 ('h','Contable'),('p','En Contabilidad registra cargos, cobros y gastos; filtra o corrige movimientos y exporta resumen PDF. En Pacientes busca por área, activa “Solo con saldo” y exporta el estado de cuenta del paciente. No ve valores clínicos. Los movimientos quedan en este dispositivo y el documento no es factura tributaria.'),
 ('page',None),
 ('h','Enfermería'),('p','En Mi área observa triage prioritario, medicamentos pendientes e ingresos. Los accesos directos abren Signos y triage, Kardex u Hospitalización. En el módulo, selecciona un paciente del área o crea uno, registra signos y prioridad manual, controla cama e ingreso/alta, y descarga informe. La validación impide presión incompatible y cama doblemente ocupada.'),
 ('h','Fisioterapia'),('p','En Mi área observa evaluaciones, planes activos y sesiones. Los accesos abren Evaluación, Planes y rutinas o Evolución. La evaluación guarda región, lateralidad, grados, Daniels y dolor. Un plan guarda objetivo, ejercicios, frecuencia y fechas; la evolución se vincula a ese plan. Se puede descargar el informe completo o solo la rutina.'),
 ('h','Guardar sin red y recuperar'),('p','Después de la primera carga Web, conserva el mismo navegador y origen. Al guardar sin internet, el cambio queda local y aparece pendiente. Al reconectar, abre Sincronización y espera la confirmación de Supabase. Si hay conflicto, lee ambas versiones antes de elegir. No borres los datos del navegador si quedan pendientes.'),
 ('small','Todos los datos de exposición deben ser ficticios. Revisen los PDF antes de compartirlos: pueden incluir información de pacientes del dispositivo.')
]
tech_manual=[
 ('h','Capas del proyecto'),('table',(['Capa','Código y tecnología'],[
  ['Frontend','React, TypeScript, Vite y CSS. src/App.tsx, src/components y src/polish.css.'],
  ['Web local','IndexedDB con stores versionados. src/core/web.ts y src/core/week3.ts. Service Worker para recursos tras primera carga.'],
  ['Escritorio','Tauri 2, Rust y SQLite. src-tauri/src/clinic.rs y migraciones 001–007.'],
  ['Nube clínica','Supabase Auth, Edge Function clinova-api y PostgreSQL; esquema clinova con RLS.'],
  ['Reportes','jsPDF en src/pdf-export.ts; archivos creados desde datos locales.']], [110,401])),
 ('h','Modelo, permisos y seguridad'),('p','La Web y el escritorio validan operaciones por rol. El Administrador mantiene usuarios y pacientes generales; Enfermería y Fisioterapia editan su propia área; Contabilidad consulta datos mínimos de paciente y edita solo movimientos financieros. El backend local controla permisos aunque un usuario intente llamar una operación fuera del menú.'),
 ('p','El login local usa PBKDF2-SHA256 con sal individual y 600 000 iteraciones. La sesión caduca por inactividad y por duración máxima; cinco fallos causan bloqueo temporal. Las contraseñas locales no se envían a Supabase.'),
 ('page',None),
 ('h','Persistencia y sincronización'),('p','SQLite incluye PK, FK, UNIQUE, CHECK y baja lógica. IndexedDB implementa operaciones equivalentes. La escritura clínica y su entrada de cola se confirman juntas. Al recuperar red, la Edge Function autentica la cuenta cloud y procesa lotes con UUID, op_id y revisión base. PostgreSQL guarda records, revisions y receipts; un conflicto conserva ambas versiones para resolución explícita.'),
 ('p','Proyecto Supabase CLINOVA: gcsodpalqwwpsiodeeil; esquema clinova con roles, members, invitations, records, revisions y receipts. Contabilidad se añadió después y sigue local. Las cuentas cloud no se crean automáticamente al registrar un usuario local.'),
 ('h','Compilación y pruebas'),('p','Desde el repositorio: npm ci, npm test y npm run build. Para escritorio: Rust y herramientas nativas Tauri; Windows necesita Microsoft C++ Build Tools y Windows SDK como herramientas de compilación, aunque la aplicación está escrita en React/TypeScript y Rust. Los ZIP de Windows y Linux corresponden a su commit de CI; deben ejecutarse para verificar instalación.'),
 ('p','Las pruebas automatizadas locales cubren 13 casos, incluida carga de 500 fichas con fake-indexeddb, permisos, CRUD, conflictos y rollback. No prueban el rendimiento de Supabase real ni sustituyen una revisión cruzada firmada por otro grupo.'),
 ('h','Archivos para explicar el código'),('table',(['Archivo','Responsabilidad'],[
  ['src/core/model.ts','Roles, tipos y validaciones.'],['src/core/web.ts y src/core/week3.ts','Operaciones IndexedDB y cola clínica.'],['src-tauri/src/clinic.rs','Operaciones SQLite y permisos de escritorio.'],['src/sync-engine.ts','Estados, reintentos y comunicación cloud.'],['supabase/schema.sql','Tablas, políticas RLS y funciones del proyecto CLINOVA.']], [220,291])),
 ('small','La Web pública en Hostinger se verificó tras el despliegue final: portada y PDF de Semana 5 responden. El repositorio contiene la misma interfaz; cada instalación conserva datos locales propios.')
]

if __name__=='__main__':
    build('SEMANA_1_CORREGIDA.pdf','Semana 1 · Arquitectura e identidad','Guía de exposición y evidencia actual. Distingue lo construido inicialmente de las ampliaciones posteriores.',week1)
    build('SEMANA_2_CORREGIDA.pdf','Semana 2 · Datos y acceso local','DER, persistencia y permisos explicados a partir del código real de CLINOVA.',week2)
    build('SEMANA_3_CORREGIDA.pdf','Semana 3 · Clínica y sincronización','Funciones de ambas áreas y flujo offline-online, con límites de la demostración.',week3)
    build('SEMANA_4_CORREGIDA.pdf','Semana 4 · Calidad y manuales','Estado verificable de QA, secuencias, manuales y binarios.',week4)
    flow=[]
    for i,(title,parts) in enumerate(roles):
        if i:flow.append(('page',None))
        flow.append(('h',title))
        flow.extend(parts)
    build('FUNCIONES_DE_LAS_CUATRO_CUENTAS.pdf','Guion de las cuatro cuentas','Qué explica y qué hace cada integrante al mostrar CLINOVA. Datos de ensayo ficticios.',flow)
    build('GUION_CUATRO_CUENTAS.pdf','Guion de las cuatro cuentas','Qué explica y qué hace cada integrante al mostrar CLINOVA. Datos de ensayo ficticios.',flow)
    build('MANUAL_USUARIO_REVISADO.pdf','Manual de usuario · CLINOVA','Instrucciones por perfil, exportaciones y trabajo sin conexión.',user_manual)
    build('MANUAL_TECNICO_REVISADO.pdf','Manual técnico · CLINOVA','Arquitectura, datos, permisos, sincronización, compilación y límites de las pruebas.',tech_manual)
