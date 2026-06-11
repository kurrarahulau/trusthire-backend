-- TrustHire AI database schema
-- This file contains all SQL used by database.py to initialize Supabase PostgreSQL.

create extension if not exists pgcrypto;

create table if not exists public.candidate_profiles (
    id uuid primary key references auth.users(id) on delete cascade,
    full_name text,
    email text,
    job_title text,
    job_type text,
    salary text,
    work_location text,
    work_mode text,
    company_name text,
    recruiter_name text,
    recruiter_email text,
    company_website text,
    job_description text,
    trust_score integer check (
        trust_score is null
        or (trust_score >= 0 and trust_score <= 100)
    ),
    risk_level text,
    recommendation text,
    created_at timestamptz not null default now()
);

comment on table public.candidate_profiles is
'TrustHire AI candidate profiles linked one-to-one with an authenticated Supabase user.';

create or replace function public.handle_new_candidate_profile()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
    insert into public.candidate_profiles (
        id,
        email,
        full_name
    )
    values (
        new.id,
        new.email,
        coalesce(new.raw_user_meta_data->>'full_name', '')
    )
    on conflict (id) do nothing;

    return new;
end;
$$;

drop trigger if exists on_auth_user_created_create_candidate_profile
on auth.users;

create trigger on_auth_user_created_create_candidate_profile
after insert on auth.users
for each row
execute function public.handle_new_candidate_profile();

alter table public.candidate_profiles enable row level security;

drop policy if exists "Users can view their own candidate profile"
on public.candidate_profiles;

create policy "Users can view their own candidate profile"
on public.candidate_profiles
for select
to authenticated
using ((select auth.uid()) = id);

drop policy if exists "Users can update their own candidate profile"
on public.candidate_profiles;

create policy "Users can update their own candidate profile"
on public.candidate_profiles
for update
to authenticated
using ((select auth.uid()) = id)
with check ((select auth.uid()) = id);

drop policy if exists "Users can insert their own candidate profile"
on public.candidate_profiles;

create policy "Users can insert their own candidate profile"
on public.candidate_profiles
for insert
to authenticated
with check ((select auth.uid()) = id);