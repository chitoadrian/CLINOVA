import {createClient} from '@supabase/supabase-js';
import {CLOUD_KEY,CLOUD_URL,cloudCall} from './sync';

export type AppointmentArea='Enfermería'|'Fisioterapia';
export type AppointmentStatus='Solicitada'|'Confirmada'|'Atendida'|'Cancelada';
export type Appointment={id:string;patient_user_id:string;area:AppointmentArea;starts_at:string;reason:string;status:AppointmentStatus;created_at:string;updated_at:string;patient_name?:string;patient_phone?:string};
export type PortalProfile={user_id:string;full_name:string;phone:string};

export const patientCloud=createClient(CLOUD_URL,CLOUD_KEY,{auth:{storageKey:'clinova-patient-portal',persistSession:true,autoRefreshToken:true,detectSessionInUrl:false}});

function check(error:{message:string}|null){if(error)throw new Error(error.message);}
export async function registerPatient(email:string,password:string,name:string,phone:string){
 const {data,error}=await patientCloud.auth.signUp({email:email.trim().toLowerCase(),password,options:{data:{portal:'patient'}}});check(error);
 if(!data.session)return 'Revisa tu correo para confirmar la cuenta. Después inicia sesión.';
 await savePatientProfile(name,phone);
 return 'Cuenta creada. Ya puedes solicitar una cita.';
}
export async function signInPatient(email:string,password:string){const {error}=await patientCloud.auth.signInWithPassword({email:email.trim().toLowerCase(),password});check(error);}
export async function signOutPatient(){const {error}=await patientCloud.auth.signOut();check(error);}
export async function getPatientProfile(){const user=(await patientCloud.auth.getUser()).data.user;if(!user)return null;const {data,error}=await patientCloud.from('patient_portal_profiles').select('user_id,full_name,phone').eq('user_id',user.id).maybeSingle();check(error);return data as PortalProfile|null;}
export async function savePatientProfile(full_name:string,phone:string){const user=(await patientCloud.auth.getUser()).data.user;if(!user)throw new Error('Inicia sesión primero.');const name=full_name.trim();if(name.length<3||name.length>100)throw new Error('Escribe tu nombre completo.');if(phone.trim().length<7||phone.trim().length>24)throw new Error('Revisa tu teléfono.');const {error}=await patientCloud.from('patient_portal_profiles').upsert({user_id:user.id,full_name:name,phone:phone.trim()},{onConflict:'user_id'});check(error);}
export async function listPatientAppointments(){const {data,error}=await patientCloud.from('appointments').select('id,patient_user_id,area,starts_at,reason,status,created_at,updated_at').order('starts_at',{ascending:true});check(error);return data as Appointment[];}
export async function bookAppointment(area:AppointmentArea,starts_at:string,reason:string){
 const user=(await patientCloud.auth.getUser()).data.user;if(!user)throw new Error('Inicia sesión primero.');
 if(!['Enfermería','Fisioterapia'].includes(area))throw new Error('Selecciona un área.');
 const at=new Date(starts_at);if(!Number.isFinite(at.valueOf())||at.getTime()<Date.now()+60*60_000)throw new Error('Elige una fecha futura con al menos una hora de anticipación.');
 const text=reason.trim();if(text.length<5||text.length>500)throw new Error('Describe brevemente el motivo (5 a 500 caracteres).');
 const {error}=await patientCloud.from('appointments').insert({patient_user_id:user.id,area,starts_at:at.toISOString(),reason:text,status:'Solicitada'});
 if(error?.code==='23505')throw new Error('Ese horario ya está reservado en el área. Elige otra hora.');
 check(error);
}
export async function cancelPatientAppointment(id:string){const {data,error}=await patientCloud.from('appointments').update({status:'Cancelada'}).eq('id',id).in('status',['Solicitada','Confirmada']).select('id').maybeSingle();check(error);if(!data)throw new Error('La cita ya cambió. Actualiza la lista.');}
export async function listStaffAppointments():Promise<Appointment[]>{const result=await cloudCall({action:'appointments_list'});return result.appointments as Appointment[];}
export async function setStaffAppointmentStatus(id:string,status:AppointmentStatus){if(!['Confirmada','Atendida','Cancelada'].includes(status))throw new Error('Estado no permitido.');await cloudCall({action:'appointment_status',id,status});}
