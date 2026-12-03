-- Portal público de pacientes. Separado del esquema clínico privado clinova.
create table if not exists public.patient_portal_profiles (
  user_id uuid primary key references auth.users(id) on delete cascade,
  full_name text not null check (char_length(trim(full_name)) between 3 and 100),
  phone text not null check (char_length(trim(phone)) between 7 and 24),
  updated_at timestamptz not null default now()
);

create table if not exists public.appointments (
  id uuid primary key default gen_random_uuid(),
  patient_user_id uuid not null references public.patient_portal_profiles(user_id) on delete cascade,
  area text not null check (area in ('Enfermería','Fisioterapia')),
  starts_at timestamptz not null check (starts_at > '2026-01-01'::timestamptz),
  reason text not null check (char_length(trim(reason)) between 5 and 500),
  status text not null default 'Solicitada' check (status in ('Solicitada','Confirmada','Atendida','Cancelada')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists appointments_patient_date_idx on public.appointments(patient_user_id,starts_at);
create index if not exists appointments_area_date_idx on public.appointments(area,starts_at);
create unique index if not exists appointments_active_slot_idx on public.appointments(area,starts_at) where status in ('Solicitada','Confirmada');

alter table public.patient_portal_profiles enable row level security;
alter table public.appointments enable row level security;

create policy portal_profile_read on public.patient_portal_profiles for select to authenticated using ((select auth.uid())=user_id);
create policy portal_profile_insert on public.patient_portal_profiles for insert to authenticated with check ((select auth.uid())=user_id);
create policy portal_profile_update on public.patient_portal_profiles for update to authenticated using ((select auth.uid())=user_id) with check ((select auth.uid())=user_id);
create policy portal_appointment_read on public.appointments for select to authenticated using ((select auth.uid())=patient_user_id);
create policy portal_appointment_insert on public.appointments for insert to authenticated with check ((select auth.uid())=patient_user_id and status='Solicitada' and starts_at>now()+interval '1 hour');
create policy portal_appointment_cancel on public.appointments for update to authenticated using ((select auth.uid())=patient_user_id and status in ('Solicitada','Confirmada')) with check ((select auth.uid())=patient_user_id and status='Cancelada');

-- El paciente solo puede pasar una cita propia a Cancelada; los demás campos permanecen fijos.
create or replace function public.clinova_appointment_guard() returns trigger language plpgsql security invoker set search_path='' as $$
begin
  if current_user <> 'service_role' then
    if new.id is distinct from old.id or new.patient_user_id is distinct from old.patient_user_id or new.area is distinct from old.area or new.starts_at is distinct from old.starts_at or new.reason is distinct from old.reason or new.created_at is distinct from old.created_at or new.status <> 'Cancelada' then
      raise exception 'Solo puedes cancelar la cita';
    end if;
  end if;
  new.updated_at=now();
  return new;
end $$;
create trigger clinova_appointment_guard before update on public.appointments for each row execute function public.clinova_appointment_guard();

grant select,insert,update on public.patient_portal_profiles to authenticated;
grant select,insert,update on public.appointments to authenticated;
revoke all on public.patient_portal_profiles,public.appointments from anon;
