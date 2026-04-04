from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from supabase import Client, create_client


def _require_env(name: str) -> str:
    """Return a required environment variable or raise a clear error."""
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def _load_schema(schema_path: Path) -> str:
    """Read schema SQL from disk and validate it is not empty."""
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")
    sql_text = schema_path.read_text(encoding="utf-8").strip()
    if not sql_text:
        raise RuntimeError(f"Schema file is empty: {schema_path}")
    return sql_text


def _is_missing_exec_sql_error(message: str) -> bool:
    """Detect common Supabase RPC errors when exec_sql function is missing."""
    lowered = message.lower()
    markers = (
        "exec_sql",
        "could not find the function",
        "pgrst202",
        "function",
        "does not exist",
        "undefined function",
    )
    return "exec_sql" in lowered and any(marker in lowered for marker in markers)


def run_schema_init() -> None:
    """Connect to Supabase and execute backend/db/schema.sql via RPC."""
    load_dotenv()

    supabase_url = _require_env("SUPABASE_URL")
    supabase_key = _require_env("SUPABASE_KEY")

    schema_path = Path(__file__).resolve().parent / "schema.sql"
    schema_sql = _load_schema(schema_path)

    print("Connecting to Supabase...")
    client: Client = create_client(supabase_url, supabase_key)

    print(f"Executing schema from: {schema_path}")
    try:
        response = client.rpc("exec_sql", {"sql": schema_sql}).execute()
    except Exception as exc:
        error_message = str(exc)
        if _is_missing_exec_sql_error(error_message):
            raise RuntimeError(
                "Supabase RPC function 'exec_sql(sql text)' was not found.\n"
                "Create it in Supabase SQL Editor, then re-run this script.\n\n"
                "Example:\n"
                "CREATE OR REPLACE FUNCTION public.exec_sql(sql text)\n"
                "RETURNS void\n"
                "LANGUAGE plpgsql\n"
                "SECURITY DEFINER\n"
                "AS $$\n"
                "BEGIN\n"
                "  EXECUTE sql;\n"
                "END;\n"
                "$$;\n"
            ) from exc
        raise RuntimeError(f"Failed to execute schema RPC: {error_message}") from exc

    if hasattr(response, "error") and getattr(response, "error") is not None:
        err_text = str(getattr(response, "error"))
        if _is_missing_exec_sql_error(err_text):
            raise RuntimeError(
                "Supabase RPC function 'exec_sql(sql text)' is missing. "
                "Create it in Supabase SQL Editor, then re-run."
            )
        raise RuntimeError(f"Schema execution returned an error: {err_text}")

    print("Schema initialization completed successfully.")


def main() -> None:
    run_schema_init()


if __name__ == "__main__":
    main()
