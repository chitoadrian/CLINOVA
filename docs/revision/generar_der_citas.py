"""DER complementario del portal de pacientes y citas (02/12/2026)."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape

target=Path(__file__).resolve().parent/'DER_PORTAL_CITAS.pdf'
w,h=landscape(A3)
c=canvas.Canvas(str(target),pagesize=(w,h))
navy=colors.HexColor('#111b24');teal=colors.HexColor('#087e92');ink=colors.HexColor('#173a4c');line=colors.HexColor('#8abac4')
c.setFillColor(colors.HexColor('#f0f7f9'));c.rect(0,0,w,h,stroke=0,fill=1)
c.setFillColor(navy);c.rect(0,h-82,w,82,stroke=0,fill=1)
c.setFillColor(colors.white);c.setFont('Helvetica-Bold',23);c.drawString(50,h-49,'CLINOVA  |  DER del portal de pacientes y citas')
c.setFont('Helvetica',10);c.drawRightString(w-50,h-46,'Complemento del DER clínico · 02/12/2026')

def box(x,y,width,height,title,rows):
 c.setFillColor(colors.white);c.setStrokeColor(line);c.setLineWidth(1.3);c.roundRect(x,y,width,height,10,stroke=1,fill=1)
 c.setFillColor(teal);c.roundRect(x,y+height-39,width,39,10,stroke=0,fill=1);c.rect(x,y+height-39,width,19,stroke=0,fill=1)
 c.setFillColor(colors.white);c.setFont('Helvetica-Bold',13);c.drawString(x+14,y+height-25,title)
 c.setFillColor(ink);c.setFont('Helvetica',10)
 for i,row in enumerate(rows):c.drawString(x+14,y+height-61-i*22,row)

box(54,340,230,260,'auth.users  [Supabase Auth]',[
 'id  UUID  PK','email  texto  UNIQUE','encrypted_password  hash',
 'confirmed_at  fecha / nulo','Una identidad por paciente','o integrante del personal'])
box(365,368,295,232,'patient_portal_profiles  [public]',[
 'user_id  UUID  PK, FK -> auth.users.id','full_name  texto  NOT NULL','phone  texto  NOT NULL',
 'updated_at  fecha','RLS: solo propietario'])
box(757,332,355,268,'appointments  [public]',[
 'id  UUID  PK','patient_user_id  UUID  FK -> profile.user_id','area  Enfermería | Fisioterapia',
 'starts_at  fecha / hora','reason  texto  5..500','status  Solicitada | Confirmada | Atendida | Cancelada',
 'created_at / updated_at  fecha','UNIQUE(area, starts_at) si activa'])
box(54,142,230,126,'clinova.members  [privado]',[
 'user_id  UUID  PK, FK -> auth.users.id','role  Admin / Enf. / Fisio / Contable','active  boolean'])

c.setStrokeColor(teal);c.setLineWidth(2)
c.line(284,474,365,474);c.line(660,474,757,474);c.line(169,340,169,268)
for x,y,t in [(302,490,'1 : 0..1'),(674,490,'1 : N'),(183,287,'personal')]:
 c.setFillColor(ink);c.setFont('Helvetica-Bold',10);c.drawString(x,y,t)

c.setFillColor(ink);c.setFont('Helvetica-Bold',14);c.drawString(365,265,'Permisos y separación')
c.setFont('Helvetica',11)
notes=[
 'El paciente solo lee y cancela sus propias citas mediante RLS. No accede al esquema clínico privado.',
 'clinova-api verifica identidad cloud y rol del personal: administrador ambas áreas; profesional solo la suya.',
 'Contable no consulta agenda. La cita no crea automáticamente una ficha clínica ni un cobro.',
 'Las reservas requieren conexión. Los datos clínicos locales siguen un flujo distinto de sincronización.'
]
for i,n in enumerate(notes):c.drawString(365,233-i*26,n)
c.setStrokeColor(line);c.line(50,66,w-50,66);c.setFont('Helvetica',9);c.drawString(50,48,'PK = clave primaria · FK = clave foránea · RLS = seguridad por fila. Esquema complementario a DER_ACTUALIZADO_LOCAL_Y_SUPABASE.pdf.')
c.save();print(target)
