from pathlib import Path

root = Path(__file__).resolve().parents[2] / 'public' / 'manuales'
changes = {
    'index.html': [
        ('<a href="pdf/ARQUITECTURA_CLINOVA.pdf">', '<a href="pdf/PORTAL_PACIENTES_Y_CITAS.pdf">Portal del paciente y agenda por área <span>PDF</span></a><a href="pdf/ARQUITECTURA_CLINOVA.pdf">'),
        ('Jeshua supervisa equipo y actividad por área; Adrian y Matias tienen accesos clínicos propios y resúmenes; Wilson filtra saldos y exporta estados de cuenta.', 'Jeshua supervisa equipo, usuarios y agenda general; Adrian y Matias tienen módulos clínicos y citas de su área; Wilson trabaja en Contabilidad. El visitante ve servicios y el paciente registrado solicita citas online.'),
    ],
    'usuario.html': [
        ('Cuatro cuentas, cuatro espacios de trabajo. Revisión según la aplicación actual.', 'Cuatro cuentas del personal y un portal separado para pacientes.'),
        ('<li>En <strong>Sincronización</strong>, consulta pendientes, errores, confirmaciones e invitaciones cloud.</li>', '<li>En <strong>Citas</strong>, con identidad cloud conectada, consulta la agenda general de ambas áreas, confirma o cancela solicitudes.</li><li>En <strong>Sincronización</strong>, consulta pendientes, errores, confirmaciones e invitaciones cloud.</li>'),
        ('<li>En <strong>Enfermería</strong>, registra pacientes, signos vitales, triage, Kardex, camas e ingresos/altas.</li>', '<li>En <strong>Citas</strong>, consulta solo las reservas de Enfermería con cuenta cloud conectada.</li><li>En <strong>Enfermería</strong>, registra pacientes, signos vitales, triage y Kardex. En Hospitalización crea cama, asigna un ingreso y pulsa Registrar alta para liberarla.</li>'),
        ('<li>En <strong>Fisioterapia</strong>, guarda evaluación, goniometría, Daniels, plan, rutina y evolución.</li>', '<li>En <strong>Citas</strong>, consulta solo las reservas de Fisioterapia con cuenta cloud conectada.</li><li>En <strong>Fisioterapia</strong>, guarda evaluación, goniometría, Daniels, plan, rutina y evolución.</li>'),
        ('<section><h2>Documentos detallados</h2>', '<section><h2>Visitante y paciente</h2><p>El visitante puede leer los servicios. Para reservar, pulsa Soy paciente, crea cuenta con correo y contraseña y confirma el correo si Supabase lo pide. Elige área, fecha futura y motivo. La cita queda Solicitada hasta que el área la confirme. En Mis citas puedes consultar y cancelar tus propias reservas. Las citas requieren internet y no muestran fichas clínicas.</p></section><section><h2>Documentos detallados</h2>'),
    ],
    'tecnico.html': [
        ('<section><h2>Compilación</h2>', '<section><h2>Portal y agenda</h2><p>El portal de pacientes usa Supabase Auth y las tablas public.patient_portal_profiles y public.appointments. RLS limita cada cuenta a sus propios datos. La Edge Function clinova-api comprueba el rol cloud del personal antes de mostrar o actualizar citas: Administrador ve ambas áreas; Enfermería y Fisioterapia solo la propia; Contable ninguna. La agenda requiere red y no forma parte de la cola clínica local.</p></section><section><h2>Compilación</h2>'),
    ],
}
for filename, replacements in changes.items():
    path=root/filename
    text=path.read_text(encoding='utf-8')
    for old,new in replacements:
        if old not in text:
            raise ValueError(f'{filename}: falta {old[:50]}')
        text=text.replace(old,new,1)
    path.write_text(text,encoding='utf-8')
    print(path)
