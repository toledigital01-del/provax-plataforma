-- Plataforma nova: produtos/permissões e uso da Athena.
-- ESCRITO, NÃO APLICADO: ainda não existe banco da plataforma nova. Aplicar só nele, nunca no banco do Prova X que está no ar.
-- Falta testar num banco de verdade.

create table public.produtos (
  id text primary key,
  nome text not null,
  hotmart_produto text unique
);

-- Guardada por e-mail: a compra de quem ainda não tem conta fica registrada e vale quando a pessoa se cadastrar.
create table public.permissoes (
  id bigint generated always as identity primary key,
  email text not null check (email = lower(email)),
  produto_id text not null references public.produtos (id),
  status text not null default 'ativa' check (status in ('ativa', 'cancelada', 'encerrada')),
  valida_ate timestamptz not null,
  transacao text,
  atualizado_em timestamptz not null default now(),
  unique (email, produto_id)
);

create table public.athena_uso (
  id bigint generated always as identity primary key,
  user_id uuid references auth.users (id) on delete set null,
  criado_em timestamptz not null default now(),
  dia date not null default ((now() at time zone 'America/Sao_Paulo')::date),
  materia text not null,
  aula text not null,
  bloco text not null,
  modelo text not null,
  estado text not null default 'reservada' check (estado in ('reservada', 'ok', 'falhou')),
  tokens_entrada int not null default 0,
  tokens_saida int not null default 0,
  custo_usd numeric(12, 6) not null default 0
);
create index athena_uso_aluno_dia_idx on public.athena_uso (user_id, dia);
create index athena_uso_criado_idx on public.athena_uso (criado_em);

alter table public.produtos enable row level security;
alter table public.permissoes enable row level security;
alter table public.athena_uso enable row level security;
revoke all on public.produtos, public.permissoes, public.athena_uso from anon, authenticated;
-- só o servidor (service_role) lê e grava essas tabelas

-- Confere o limite do dia e o teto do mês e já reserva a pergunta, uma de cada vez (a trava evita duas passarem juntas).
create or replace function public.athena_reservar(
  p_user uuid, p_materia text, p_aula text, p_bloco text, p_modelo text, p_limite int, p_teto_usd numeric, p_reserva_usd numeric
) returns jsonb
language plpgsql security definer set search_path to 'public'
as $$
declare
  v_hoje date := (now() at time zone 'America/Sao_Paulo')::date;
  v_usadas int;
  v_gasto numeric;
  v_id bigint;
begin
  perform pg_advisory_xact_lock(hashtext('athena'));
  select count(*) into v_usadas from public.athena_uso where user_id = p_user and dia = v_hoje and estado <> 'falhou';
  if v_usadas >= p_limite then
    return jsonb_build_object('ok', false, 'motivo', 'limite');
  end if;
  select coalesce(sum(custo_usd), 0) into v_gasto from public.athena_uso
    where criado_em >= (date_trunc('month', now() at time zone 'America/Sao_Paulo') at time zone 'America/Sao_Paulo');
  if v_gasto + p_reserva_usd > p_teto_usd then
    return jsonb_build_object('ok', false, 'motivo', 'teto');
  end if;
  insert into public.athena_uso (user_id, materia, aula, bloco, modelo, custo_usd)
    values (p_user, p_materia, p_aula, p_bloco, p_modelo, p_reserva_usd) returning id into v_id;
  return jsonb_build_object('ok', true, 'id', v_id, 'restantes', p_limite - v_usadas - 1);
end;
$$;

create or replace function public.athena_concluir(p_id bigint, p_estado text, p_entrada int, p_saida int, p_custo_usd numeric)
returns void
language sql security definer set search_path to 'public'
as $$
  update public.athena_uso set estado = p_estado, tokens_entrada = p_entrada, tokens_saida = p_saida, custo_usd = p_custo_usd
  where id = p_id and estado = 'reservada';
$$;

revoke all on function public.athena_reservar(uuid, text, text, text, text, int, numeric, numeric) from public, anon, authenticated;
revoke all on function public.athena_concluir(bigint, text, int, int, numeric) from public, anon, authenticated;
grant execute on function public.athena_reservar(uuid, text, text, text, text, int, numeric, numeric) to service_role;
grant execute on function public.athena_concluir(bigint, text, int, int, numeric) to service_role;
