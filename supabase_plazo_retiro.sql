-- Aplicar despues de supabase_inscripciones.sql.
-- El estudiante puede retirarse hasta un mes calendario desde la inscripcion.
-- Una reinscripcion inicia un plazo nuevo, porque beeweek_student_enroll
-- actualiza inscrito_en al guardar de nuevo.
create or replace function private.beeweek_student_withdraw(
    p_token text, p_materia_id integer, p_curso_id integer)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare actor_id bigint;
        fecha_inscripcion timestamptz;
begin
    actor_id := private.beeweek_require_session(p_token);
    if not exists (select 1 from public.usuarios where id = actor_id and rol = 'Estudiante') then
        raise exception 'Solo Estudiante puede retirarse' using errcode = '42501';
    end if;

    select i.inscrito_en into fecha_inscripcion
    from private.beeweek_inscripciones i
    where i.usuario_id = actor_id and i.materia_id = p_materia_id
      and i.curso_id = p_curso_id and i.estado = 'Inscrito'
    for update;
    if not found then
        raise exception 'No tienes una inscripcion activa en esa materia' using errcode = 'P0002';
    end if;
    if now() > fecha_inscripcion + interval '1 month' then
        raise exception 'El plazo de un mes para retirarte de esta materia ya vencio'
            using errcode = '23514';
    end if;

    update private.beeweek_inscripciones
    set estado = 'Retirado', retirado_en = now()
    where usuario_id = actor_id and materia_id = p_materia_id
      and curso_id = p_curso_id and estado = 'Inscrito';
    return pg_catalog.jsonb_build_object('materia_id', p_materia_id,
        'curso_id', p_curso_id, 'estado', 'Retirado');
end;
$$;
