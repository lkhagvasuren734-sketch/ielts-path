#!/usr/bin/env python3
"""Read-only IELTS PATH audio protection and local curriculum/audio archive.
No TTS provider calls, no production mutations, no credentials in files/argv.
Requires PostgreSQL client tools compatible with the server and Python 3.9+.
"""
import argparse
import datetime as dt
import getpass
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.parse import urlsplit, unquote

BASE_COMMIT = "c9cc14959eecbdfaa08d22558cea51f4ceee651b"
SQL = r"""
WITH protected AS (
 SELECT 'exercise_audio' AS scope,id::text AS key,octet_length(data)::bigint AS bytes,encode(sha256(convert_to(jsonb_build_array(id,exercise_id,script_hash,voices,encode(sha256(data),'hex'))::text,'UTF8')),'hex') AS fingerprint FROM exercise_audio
 UNION ALL SELECT 'ielts_audio',id::text,octet_length(data)::bigint,encode(sha256(convert_to(jsonb_build_array(id,test_id,part_index,script_hash,voices,encode(sha256(data),'hex'))::text,'UTF8')),'hex') FROM ielts_audio
 UNION ALL SELECT 'speech_clips',id::text,octet_length(data)::bigint,encode(sha256(convert_to(jsonb_build_array(id,key,kind,encode(sha256(data),'hex'))::text,'UTF8')),'hex') FROM speech_clips
 UNION ALL SELECT 'exercise_transcripts',e.id::text,0::bigint,encode(sha256(convert_to(jsonb_build_array(e.id,e.lesson_id,e.assessment_id,e.audio_transcript,e.audio_url,e.data->'voices',c.cefr_level)::text,'UTF8')),'hex') FROM exercises e LEFT JOIN lessons l ON l.id=e.lesson_id LEFT JOIN modules m ON m.id=l.module_id LEFT JOIN courses c ON c.id=m.course_id WHERE e.audio_transcript IS NOT NULL OR e.audio_url IS NOT NULL
 UNION ALL SELECT 'ielts_listening_parts',t.id::text||':'||p.ordinality::text,0::bigint,encode(sha256(convert_to(jsonb_build_array(t.id,p.ordinality,p.part->'transcript',p.part->'voices')::text,'UTF8')),'hex') FROM ielts_tests t CROSS JOIN LATERAL jsonb_array_elements(t.content->'parts') WITH ORDINALITY AS p(part,ordinality) WHERE t.skill='listening'
 UNION ALL SELECT 'lesson_media',id::text,0::bigint,encode(sha256(convert_to(jsonb_build_array(id,lesson_id,transcript,media_url,data)::text,'UTF8')),'hex') FROM lesson_content WHERE transcript IS NOT NULL OR media_url IS NOT NULL
), summarized AS (SELECT scope,count(*)::bigint AS records,sum(bytes)::bigint AS bytes,encode(sha256(convert_to(string_agg(key||':'||fingerprint,',' ORDER BY key),'UTF8')),'hex') AS sha256 FROM protected GROUP BY scope)
SELECT scope,records,bytes,sha256 FROM summarized ORDER BY scope
"""
TABLES = ("courses", "modules", "lessons", "lesson_content", "assessments",
          "exercises", "questions", "ielts_tests", "exercise_audio", "ielts_audio",
          "speech_clips")
REQUIRED_SCOPES = {"exercise_audio", "exercise_transcripts", "ielts_audio",
                   "ielts_listening_parts", "speech_clips"}
SOURCE_LOCKS = (
    "backend/app/services/tts.py", "backend/app/services/eleven.py",
    "backend/app/services/audio_style.py", "backend/app/services/casting.py",
    "backend/app/services/openai_tts.py", "backend/app/services/ai_voice_phrases.py",
    "backend/app/seed/phrases_data.py", "backend/app/seed/phrases_more.py",
    "backend/app/seed/phrases_scenes.py", "backend/app/seed/level_test_data.py",
    "backend/app/services/level_test.py", "backend/app/seed/practical_ai_voice_manifest.json",
)
def check_tool(name):
    if not shutil.which(name):
        raise RuntimeError(f"{name} not found. Install PostgreSQL client tools (server was version 18) and add them to PATH.")

def run(cmd, env=None, capture=False):
    # Never put the connection URL or password on the command line.
    r = subprocess.run(cmd, env=env, text=True, stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                       stderr=subprocess.PIPE)
    if r.returncode:
        # Avoid displaying arbitrary server/client error text that might contain credentials.
        raise RuntimeError(f"{Path(cmd[0]).name} failed (exit {r.returncode}). Check the external URL, network/SSL access and client version.")
    return r.stdout if capture else ""

def connection_env():
    url = os.getenv("IELTS_PATH_DATABASE_URL") or getpass.getpass("Paste Render External Database URL (hidden): ")
    p = urlsplit(url)
    if p.scheme not in ("postgresql", "postgres") or not p.hostname or not p.username or not p.password or not p.path.strip("/"):
        raise RuntimeError("Expected a complete PostgreSQL External Database URL from your Render database.")
    env = {k:v for k,v in os.environ.items() if not k.startswith("PG") and k != "IELTS_PATH_DATABASE_URL"}
    env.update(PGHOST=p.hostname, PGPORT=str(p.port or 5432), PGUSER=unquote(p.username),
               PGPASSWORD=unquote(p.password), PGDATABASE=unquote(p.path.lstrip("/")),
               PGSSLMODE="require", PGCONNECT_TIMEOUT="15",
               PGOPTIONS="-c default_transaction_read_only=on")
    return env

def fingerprint(env):
    check_tool("psql")
    result = run(["psql","-X","-q","-A","-t","-v","ON_ERROR_STOP=1","-c",
                  "SELECT coalesce(jsonb_agg(x ORDER BY x.scope),'[]'::jsonb) FROM ("+SQL+") x"], env, True)
    data = json.loads(result)
    normalize(data)
    return data

def normalize(rows):
    by_scope = {}
    for r in rows:
        scope = r["scope"]
        if scope in by_scope:
            raise RuntimeError("Duplicate scope in manifest.")
        digest = r["sha256"]
        if len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest):
            raise RuntimeError("Invalid manifest fingerprint.")
        by_scope[scope] = (int(r["records"]),int(r["bytes"]),digest)
    if not REQUIRED_SCOPES.issubset(by_scope):
        raise RuntimeError("Incomplete fingerprint; refusing to mark audio as protected.")
    return by_scope

def differences(old,new):
    a,b = normalize(old),normalize(new)
    return [k for k in sorted(set(a)|set(b)) if a.get(k) != b.get(k)]

def read_baseline(path):
    b = json.loads(path.read_text(encoding="utf-8"))
    if b.get("schema_version") != 1:
        raise RuntimeError("Unsupported manifest format.")
    normalize(b["scopes"])
    return b["scopes"]

def sha256_file(file):
    h = hashlib.sha256()
    with file.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def verify_source():
    check_tool("git")
    changes=run(["git","diff","--name-only",BASE_COMMIT,"--",*SOURCE_LOCKS],capture=True).strip()
    if changes:
        print("BLOCK: protected audio source changed:\n"+changes)
        return 1
    print("Locked audio, phrase and placement source files match the pre-V5 commit.")
    print("Mixed lesson seed files still require the database fingerprint check.")
    return 0

def backup(args, env, old):
    for tool in ("pg_dump","pg_restore","psql"):
        check_tool(tool)
    print("Reading fingerprints before archive (may take a little while)...",flush=True)
    before=fingerprint(env)
    mismatch=differences(old,before)
    if mismatch:
        print("WARNING: current database differs from the baseline: "+", ".join(mismatch))
        print("Preserving current content anyway; verification will be marked as not passed.")
    out=Path(args.output).expanduser().resolve()
    out.mkdir(parents=True,exist_ok=True)
    stamp=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    target=out/f"IELTS_PATH_curriculum_audio_{stamp}.dump"
    partial=target.with_suffix(".dump.partial")
    if target.exists() or partial.exists():
        raise RuntimeError("Archive already exists; choose another destination.")
    print("Exporting the curriculum and all three audio tables. No user, payment or attempt tables selected.",flush=True)
    cmd=["pg_dump","-Fc","-Z","6","--no-owner","--no-acl","-f",str(partial)]
    for table in TABLES:
        cmd.extend(["--table","public."+table])
    try:
        run(cmd,env)
        listing=run(["pg_restore","--list",str(partial)],capture=True)
        absent=[t for t in TABLES if not any("TABLE DATA public "+t+" " in line for line in listing.splitlines())]
        if absent:
            raise RuntimeError("Archive missing table-data entries: "+", ".join(absent))
        archive_sha=sha256_file(partial)
        partial.rename(target)
    except BaseException:
        partial.unlink(missing_ok=True)
        raise
    print("Archive created. Rechecking live audio fingerprints...",flush=True)
    post_error=None
    try:
        after=fingerprint(env)
        changed=differences(before,after)
    except Exception as exc:
        after=None
        changed=[]
        post_error=str(exc)
    report={"schema_version":1,"archive":target.name,"archive_bytes":target.stat().st_size,
            "archive_sha256":archive_sha,"captured_utc":stamp,"tables":list(TABLES),
            "baseline_differences":mismatch,"during_backup_differences":changed,
            "post_check_error":post_error,"before":before,"after":after,
            "toc_verified":True,"restore_tested":False,
            "verified_against_baseline":not mismatch and not changed and post_error is None}
    manifest=target.with_suffix(".manifest.json")
    manifest.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"Archive: {target}\nManifest: {manifest}")
    if report["verified_against_baseline"]:
        print("PASS: all protected fingerprints match the baseline before and after the export.")
    else:
        print("WARNING: archive exists, but verification did not pass. Keep it and investigate before deploying V5.")
    print("A successful list and fingerprint check is not a restore test. Store the archive privately in two locations.")
    return 0 if report["verified_against_baseline"] else 1

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("backup","verify","verify-source"))
    parser.add_argument("--baseline",type=Path,default=Path(__file__).resolve().with_name("IELTS_PATH_audio_baseline_2026-12-24.json"))
    parser.add_argument("--output",default=str(Path.home()/"IELTS_PATH_Backups"))
    args=parser.parse_args()
    if args.action=="verify-source":
        return verify_source()
    old=read_baseline(args.baseline)
    env=connection_env()
    if args.action=="backup":
        return backup(args,env,old)
    changed=differences(old,fingerprint(env))
    if changed:
        print("BLOCK: protected content changed: "+", ".join(changed))
        return 1
    print("PASS: protected audio bytes, references, voices and transcripts match the baseline.")
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (RuntimeError,ValueError,OSError,KeyError) as e:
        print("STOP:",e,file=sys.stderr)
        sys.exit(2)
