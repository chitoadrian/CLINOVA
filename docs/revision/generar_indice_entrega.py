"""Portada e índice de la entrega académica actual de CLINOVA."""
from generar_revision_02_dic import build

parts = [
    ('h', 'Identificación del proyecto'),
    ('table', (['Dato', 'Información'], [
        ['Institución', 'Unidad Educativa Montepiedra'],
        ['Asignatura y curso', 'Diseño y Desarrollo Web · 3.º de Bachillerato · Grupo 3'],
        ['Sistema', 'CLINOVA · Clínica Sanpichito'],
        ['Equipo', 'Jeshua Sánchez Alcívar, Wilson Pinela, Adrian Chito Vargas y Matias Muñiz'],
        ['Web y código', 'orange-seal-508462.hostingersite.com · github.com/chitoadrian/CLINOVA'],
    ], [145, 366])),
    ('h', 'Contenido de esta entrega'),
    ('p', 'Las carpetas 01 a 05 reúnen las evidencias de cada semana. La carpeta 06 contiene los diagramas para impresión y la 07 reúne manuales, funciones por cuenta y guía de exposición. Código y Web compilada se entregan aparte dentro del mismo ZIP. Los documentos corregidos describen la implementación actual; las entregas originales se conservan en el repositorio como historial.'),
    ('table', (['Semana', 'Evidencia principal'], [
        ['1 · Inicio', 'Identidad CLINOVA, integrantes y roles, Gantt, casos de uso, bocetos y base React/Tauri.'],
        ['2 · Datos', 'DER, IndexedDB/SQLite, migraciones, CRUD y autenticación local con permisos.'],
        ['3 · Clínica', 'DFD, Enfermería, Fisioterapia, cola de sincronización y Supabase.'],
        ['4 · Calidad', 'Pruebas locales, secuencias, manuales y compilaciones de escritorio de una versión anterior.'],
        ['5 · Defensa', 'Pitch, manuales finales, arquitectura y demostración preparada; la exposición ante el profesor aún no se ha realizado.'],
    ], [111, 400])),
    ('h', 'Qué hace cada cuenta'),
    ('p', 'Jeshua coordina, administra usuarios y directorio, consulta la agenda general y exporta informes. Wilson registra cargos, cobros y pagos, consulta saldos y exporta estados de cuenta; sus finanzas siguen locales. Adrian registra Enfermería, triage, Kardex y hospitalización y ve las citas de su área. Matias registra evaluación, planes, rutinas y evolución y ve las citas de Fisioterapia. Ninguna de estas cuentas tiene el mismo menú clínico que otra.'),
    ('p', 'El visitante puede ver los servicios; el paciente usa una cuenta distinta de Supabase Auth para pedir y consultar sus citas. Las citas necesitan internet y una cuenta cloud conectada para que el personal las atienda. Una reserva no crea automáticamente una ficha clínica.'),
    ('page', None),
    ('h', 'Material para imprimir'),
    ('table', (['Documento', 'Uso en la exposición'], [
        ['Gantt actualizado', 'Fechas, responsables, entregables y avance real de las cinco semanas.'],
        ['Casos de uso', 'Actores y funciones; señalar la ampliación Contable y paciente.'],
        ['DER clínico + DER de citas', 'Tablas locales, intercambio Supabase y ampliación del portal.'],
        ['DFD de sincronización', 'Cola local, detección de red, API, confirmaciones y conflictos.'],
        ['Secuencias', 'Pasos de guardado y comunicación entre componentes.'],
    ], [190, 321])),
    ('p', 'Imprime los cinco grupos de diagramas anteriores, preferiblemente en A3 para que se lean las relaciones. Lleva los bocetos iniciales como apoyo visual. El pitch, los manuales y los cinco resúmenes semanales pueden mostrarse desde el ZIP; si el profesor pide copia física, se imprimen desde sus PDF.'),
    ('h', 'Comprobaciones y límites que deben decirse con honestidad'),
    ('b', 'Las 13 pruebas locales y la compilación Web pasaron el 03/12/2026. La portada con acceso de paciente y el DER del portal respondieron en Hostinger.'),
    ('b', 'La migración de citas y la API están desplegadas en el proyecto Supabase CLINOVA. Aún se requiere una reserva real con correo confirmado y cuenta profesional cloud para demostrar el recorrido completo.'),
    ('b', 'El dinero de Contabilidad no se sincroniza; los instaladores anteriores no incluyen automáticamente el portal nuevo. La defensa ante el profesor y las pruebas en los dos sistemas de escritorio siguen sin acta de ejecución.'),
    ('small', 'Usa pacientes ficticios en la demostración. Las contraseñas del equipo no se incluyen en este ZIP público.'),
]

if __name__ == '__main__':
    build('INDICE_FORMAL_Y_GUIA_DE_IMPRESION.pdf', 'CLINOVA · Entrega académica integral',
          'Índice de las cinco semanas, funciones por perfil y material de impresión · revisión 03/12/2026.', parts)
