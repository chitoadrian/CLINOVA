import {useEffect,useState} from 'react';
import {Activity,BedDouble,ClipboardList,FileDown,HeartPulse,Pill,TrendingUp,Users} from 'lucide-react';
import {request} from '../db';
import type {Area,Patient,RecordEntry} from '../core/model';
import type {ClinicalItem,ItemKind} from '../core/clinical';
import {exportAreaSummaryPdf} from '../pdf-export';

type Tab=ItemKind|'encounter';
export default function AreaOverview({area,patients,records,onOpen}:{area:Area;patients:Patient[];records:RecordEntry[];onOpen:(tab?:Tab,patientId?:string)=>void}){
 const [error,setError]=useState(''),[items,setItems]=useState<ClinicalItem[]>([]);
 useEffect(()=>{let active=true;const refresh=()=>void request<ClinicalItem[]>('clinical_data').then(data=>{if(active)setItems(data.filter(i=>i.area===area));}).catch(e=>{if(active)setError(String(e));});refresh();window.addEventListener('clinova-data-changed',refresh);return()=>{active=false;window.removeEventListener('clinova-data-changed',refresh);};},[area]);
 const areaPatients=patients.filter(p=>p.area===area),areaRecords=records.filter(r=>r.kind===area),nurse=area==='Enfermería';
 const waiting=areaPatients.filter(p=>p.status==='En espera').length,inCare=areaPatients.filter(p=>p.status==='En atención').length;
 const urgent=areaRecords.filter(r=>['Rojo','Naranja'].includes(r.values.triage)).length;
 const pendingMeds=items.filter(i=>i.kind==='kardex'&&i.values.state==='Pendiente').length;
 const admissions=items.filter(i=>i.kind==='admission'&&!i.values.discharged_at).length;
 const freeBeds=items.filter(i=>i.kind==='bed'&&i.values.state==='Disponible'&&!items.some(a=>a.kind==='admission'&&!a.values.discharged_at&&a.reference_id===i.id)).length;
 const plans=items.filter(i=>i.kind==='routine'&&i.values.state==='Activo').length;
 const sessions=items.filter(i=>i.kind==='evolution').length;
 const progressPatients=new Set(items.filter(i=>i.kind==='evolution').map(i=>i.patient_id)).size;
 const cards=nurse?[[<Users/>,areaPatients.length,'Pacientes de Enfermería'],[<HeartPulse/>,urgent,'Triage rojo o naranja'],[<Pill/>,pendingMeds,'Medicaciones pendientes'],[<BedDouble/>,admissions,'Ingresos activos']]:[[<Users/>,areaPatients.length,'Pacientes de Fisioterapia'],[<ClipboardList/>,areaRecords.length,'Evaluaciones'],[<Activity/>,plans,'Planes activos'],[<TrendingUp/>,sessions,'Sesiones de evolución']];
 const shortcuts:{tab:Tab;title:string;detail:string}[]=nurse?[{tab:'encounter',title:'Signos y triage',detail:`${urgent} registros prioritarios`},{tab:'kardex',title:'Kardex',detail:`${pendingMeds} medicamentos pendientes`},{tab:'admission',title:'Hospitalización',detail:`${admissions} ingresos · ${freeBeds} camas libres`}]:[{tab:'encounter',title:'Evaluación biomecánica',detail:`${areaRecords.length} evaluaciones`},{tab:'routine',title:'Planes y rutinas',detail:`${plans} planes activos`},{tab:'evolution',title:'Evolución',detail:`${progressPatients} pacientes con seguimiento`}];
 const recent=[...areaRecords].sort((a,b)=>(b.created_at??b.createdAt).localeCompare(a.created_at??a.createdAt)).slice(0,5),names=new Map(areaPatients.map(p=>[p.id,p.name]));
 return <div className={`area-overview ${nurse?'area-nurse':'area-physio'}`}>
  <section className="area-hero"><div><span>{nurse?'CUIDADO Y SEGUIMIENTO':'MOVIMIENTO Y REHABILITACIÓN'}</span><h2>{nurse?'Atención de Enfermería':'Espacio de Fisioterapia'}</h2><p>{nurse?'Prioriza pacientes, controla medicamentos y supervisa camas e ingresos.':'Organiza evaluaciones, planes personalizados y la evolución de cada paciente.'}</p><div className="area-hero-actions"><button onClick={()=>onOpen('encounter')}>{nurse?<HeartPulse size={16}/>:<Activity size={16}/>} Abrir módulo</button><button onClick={()=>void exportAreaSummaryPdf(area,areaPatients,areaRecords,items).catch(e=>setError(String(e)))}><FileDown size={16}/> Resumen del área PDF</button></div></div><span className="area-hero-icon">{nurse?<HeartPulse size={96}/>:<Activity size={96}/>}</span></section>
  {error&&<p className="alert error" role="alert">{error}</p>}
  <section className="area-kpis" aria-label={`Indicadores de ${area}`}>{cards.map(([icon,value,label])=><article key={String(label)}>{icon}<strong>{value}</strong><span>{label}</span></article>)}</section>
  <section className="panel area-shortcuts"><div className="panel-title"><div><h2>Herramientas de {area}</h2><p>Abre directamente la tarea que necesitas realizar.</p></div></div><div className="area-shortcut-grid">{shortcuts.map(s=><button key={s.tab} onClick={()=>onOpen(s.tab)}><strong>{s.title}</strong><span>{s.detail}</span></button>)}</div></section>
  <div className="area-bottom"><section className="panel"><div className="panel-title"><div><h2>Pacientes para continuar</h2><p>{inCare} en atención · {waiting} en espera.</p></div></div><div className="area-list">{areaPatients.filter(p=>p.status!=='Alta').slice(0,6).map(p=><button key={p.id} onClick={()=>onOpen('encounter',p.id)}><span className="patient-avatar">{p.name.charAt(0)}</span><span><strong>{p.name}</strong><small>{p.reason}</small></span><em>{p.status}</em></button>)}{!areaPatients.some(p=>p.status!=='Alta')&&<p className="empty">No hay pacientes activos. Puedes registrar uno en el módulo.</p>}</div></section>
  <section className="panel"><div className="panel-title"><div><h2>{nurse?'Atenciones recientes':'Evaluaciones recientes'}</h2><p>Últimos registros locales de {area}.</p></div></div><div className="area-history">{recent.map(r=><div key={r.id}><span className="history-dot"/><div><strong>{names.get(r.patientId)??'Paciente'}</strong><small>{r.author} · {new Date(r.created_at??r.createdAt).toLocaleDateString('es-EC')}</small></div></div>)}{!recent.length&&<p className="empty">Todavía no hay registros en esta área.</p>}</div></section></div>
 </div>;
}
