# CLAUDE.md — Granolaupdater

Sincroniza las reuniones de Granola con el vault de Obsidian. Corre solo cada noche a las 21:00 (tarea `GranolaSyncDaily`, sin LLM). Lee `AVANCE.md` antes de trabajar. Repo: github.com/naxbara/granola-sync (privado, `main`).

- **`config.yaml`**: `vault_path` es **la fuente de la ruta del vault** para DailyDigest, ProfileScout, IndiceClases y las skills. Cambiarla los mueve a todos. También `sync.transcript_mode`, `calendar.enabled`, `indices.enabled` y `enrichment.enabled`.
- Las credenciales se detectan solas en `%APPDATA%\Granola\supabase.json`. No leerlas.

## Reglas que ya costaron un error

- **Se desduplica por `granola_id`, no por título.** Las notas de `Transcripciones/` repiten el id de su reunión y quedan fuera del mapa por `type: transcripcion`: cualquier script del vault que mapee `id → nota` tiene que hacer lo mismo. El parecido de títulos solo mira notas sin id, hechas a mano.
- **Una reunión editada en Granola se avisa, no se regenera** («Changed upstream, not regenerated»): regenerar pisa la nota y borra lo que agregaron `enrich-vault` y `personas-vault`.
- **La transcripción va en una nota aparte** (`transcript_mode: separate`).
- **Los asistentes** se resuelven en cascada: Granola, Google Calendar (solo lectura), `Personas/`.
- **`Indices/` se regenera al final** de cada sync que escriba notas. Best-effort: si falla, avisa y el sync termina bien.
- **Perfil del vault** (`sc_vault`, extra `profile`): lee `<vault>/vault.yaml`. Precedencia: `config.yaml` > perfil > defaults. Las palabras que escribe en las notas viven en `vocab.py`. Los índices salen de `sc_vault` (`indices.engine: auto`); para volver atrás, `script`.

## Comandos

```bash
pip install -e ".[dev]"
granola-sync                                      # últimas 24 h
granola-sync --mode=historical --from=2024-01-01
granola-sync --mode=verify                        # integridad de las notas
granola-sync --mode=dry-run                       # sin escribir
pytest                                            # incluye un golden de sync completo en tests/fixtures/golden_sync/
```

No correr `granola-sync` a mano para leer una reunión del día: se lee desde la API en solo lectura.
