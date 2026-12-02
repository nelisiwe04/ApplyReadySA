"""ApplyReady SA local prototype server (Python standard library only)."""
from __future__ import annotations

import hashlib
import json
import os
import re
import secrets
import sqlite3
import time
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get("APPLYREADY_DB", ROOT / "applyready.db"))
HOST = os.environ.get("APPLYREADY_HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", os.environ.get("APPLYREADY_PORT", "8000")))
SESSION_SECONDS = 7 * 24 * 60 * 60
COOKIE_NAME = "applyready_session"
COOKIE_SECURE = os.environ.get("APPLYREADY_SECURE_COOKIE", "0") == "1"
PBKDF2_ROUNDS = 310_000
MAX_BODY = 64 * 1024

SEED = [
    {"id":"tut-merit-27","name":"TUT Merit Bursary","provider":"Student Funding Demo","type":"Bursary","field":"All faculties","deadline":"2027-01-31","amount":"Varies by qualification","location":"Pretoria / all campuses","description":"A sample merit-based funding listing to demonstrate how students can review a bursary and track its requirements.","criteria":["Registered or intending to register at TUT","Academic performance meets the provider's stated threshold","South African citizen or permanent resident"],"documents":["Certified ID copy","Latest academic record","Proof of registration or acceptance"],"keywords":"academic merit funding undergraduate"},
    {"id":"eng-future-27","name":"Future Engineers Bursary","provider":"Engineering Fund Demo","type":"Bursary","field":"Engineering & Built Environment","deadline":"2027-02-14","amount":"Tuition and study support","location":"South Africa","description":"A sample engineering bursary listing with a document checklist and a place to assess your fit.","criteria":["Studying an engineering or built-environment qualification","Meet the provider's academic requirements","Financial need may be considered"],"documents":["Certified ID copy","Academic transcript","Motivation letter","Proof of household income"],"keywords":"engineering civil electrical mechanical"},
    {"id":"grad-digital-27","name":"Digital Skills Graduate Internship","provider":"Digital Futures Demo","type":"Internship","field":"IT, Data & Business","deadline":"2027-02-28","amount":"Monthly stipend","location":"Pretoria / hybrid","description":"A sample graduate internship for students exploring technology, data, and business roles.","criteria":["Final-year student or recent graduate","Relevant IT, data, or business qualification","Able to work in Pretoria"],"documents":["CV","Certified ID copy","Academic transcript","Cover letter"],"keywords":"technology software data graduate internship"},
    {"id":"public-service-27","name":"Public Service Internship Programme","provider":"Service Pathways Demo","type":"Internship","field":"Business, HR & Public Management","deadline":"2027-03-12","amount":"Monthly stipend","location":"Gauteng","description":"A sample public-sector internship listing designed to demonstrate application tracking.","criteria":["South African citizen aged 18-35","Diploma or degree in a related field","No previous internship in the same programme"],"documents":["CV","Certified ID copy","Qualification or academic record","Completed application form"],"keywords":"government public service human resources administration"},
    {"id":"women-tech-27","name":"Women in Technology Study Grant","provider":"Tech Access Demo","type":"Bursary","field":"Computing & Information Technology","deadline":"2027-03-20","amount":"Partial tuition grant","location":"South Africa","description":"A sample grant listing for students who want to explore opportunities in technology.","criteria":["Enrolled in a computing or IT qualification","Meet the fund's academic requirements","Provide a short statement of interest"],"documents":["Certified ID copy","Latest academic record","Short motivation","Proof of registration"],"keywords":"women computing IT technology grant"},
    {"id":"finance-grad-27","name":"Finance Graduate Trainee","provider":"Career Launch Demo","type":"Internship","field":"Accounting & Finance","deadline":"2027-04-05","amount":"Paid trainee programme","location":"Johannesburg","description":"A sample trainee opportunity for students interested in starting a career in finance.","criteria":["Accounting, finance, or economics qualification","Good communication skills","Available for the full programme"],"documents":["CV","Certified ID copy","Academic transcript","Cover letter"],"keywords":"accounting finance economics graduate trainee"}
]

def connect():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db

def initialize():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connect() as db:
        db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
        for item in SEED:
            item.setdefault("sourceUrl", None)
            item.setdefault("verifiedAt", None)
            db.execute("INSERT OR IGNORE INTO opportunities(id,payload,is_demo,source_url,verified_at) VALUES(?,?,1,?,?)",
                       (item["id"], json.dumps(item, ensure_ascii=False), item["sourceUrl"], item["verifiedAt"]))
        db.execute("DELETE FROM sessions WHERE expires_at < ?", (int(time.time()),))

def token_hash(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

class Handler(SimpleHTTPRequestHandler):
    server_version = "ApplyReadyPrototype/1.0"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.log_date_time_string(), fmt % args))

    def send_head(self):
        # SimpleHTTPRequestHandler serves files from the project folder. Never expose
        # the account database (including SQLite journal files) as a static asset.
        candidate = Path(super().translate_path(self.path)).resolve()
        db_file = DB_PATH.resolve()
        if candidate == db_file or candidate.name in {db_file.name, db_file.name + "-wal", db_file.name + "-shm", "server.py", "schema.sql"}:
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return None
        return super().send_head()

    def send_json(self, status, payload, headers=None):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if headers:
            for key, value in headers:
                self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def read_json(self):
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise ValueError("Invalid request size")
        if size < 1 or size > MAX_BODY:
            raise ValueError("Request body must be between 1 byte and 64 KB")
        try:
            return json.loads(self.rfile.read(size))
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ValueError("Request body must be valid JSON")

    def cookie_value(self):
        cookies = SimpleCookie()
        try:
            cookies.load(self.headers.get("Cookie", ""))
            return cookies[COOKIE_NAME].value if COOKIE_NAME in cookies else None
        except Exception:
            return None

    def user_session(self):
        raw = self.cookie_value()
        if not raw:
            return None
        with connect() as db:
            row = db.execute("SELECT s.id_hash,s.csrf_token,s.expires_at,u.id,u.name,u.email FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.id_hash=?",
                             (token_hash(raw),)).fetchone()
            if not row:
                return None
            if row["expires_at"] < int(time.time()):
                db.execute("DELETE FROM sessions WHERE id_hash=?", (row["id_hash"],))
                return None
            return dict(row)

    def create_session(self, user_id):
        raw = secrets.token_urlsafe(32)
        csrf = secrets.token_urlsafe(24)
        expiry = int(time.time()) + SESSION_SECONDS
        with connect() as db:
            db.execute("INSERT INTO sessions(id_hash,user_id,csrf_token,expires_at) VALUES(?,?,?,?)",
                       (token_hash(raw), user_id, csrf, expiry))
        cookie = f"{COOKIE_NAME}={raw}; Path=/; HttpOnly; SameSite=Lax; Max-Age={SESSION_SECONDS}"
        if COOKIE_SECURE:
            cookie += "; Secure"
        return csrf, cookie

    def require_session(self):
        session = self.user_session()
        if not session:
            self.send_json(HTTPStatus.UNAUTHORIZED, {"error":"Please sign in to continue."})
            return None
        return session

    def check_origin(self):
        origin = self.headers.get("Origin")
        if origin:
            parsed = urlparse(origin)
            host = self.headers.get("Host", "")
            if parsed.netloc.lower() != host.lower() or parsed.scheme not in ("http", "https"):
                self.send_json(HTTPStatus.FORBIDDEN, {"error":"Cross-origin request rejected."})
                return False
        return True

    def check_csrf(self, session):
        if not self.check_origin():
            return False
        if not secrets.compare_digest(self.headers.get("X-CSRF-Token", ""), session["csrf_token"]):
            self.send_json(HTTPStatus.FORBIDDEN, {"error":"Your session token is missing or expired. Refresh and try again."})
            return False
        return True

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            self.send_response(HTTPStatus.FOUND)
            self.send_header("Location", "/login.html" if not self.user_session() else "/index.html")
            self.end_headers()
            return
        if path == "/index.html" and not self.user_session():
            self.send_response(HTTPStatus.FOUND)
            self.send_header("Location", "/login.html")
            self.end_headers()
            return
        if path == "/api/me":
            session = self.user_session()
            if not session:
                self.send_json(HTTPStatus.OK, {"user":None})
            else:
                self.send_json(HTTPStatus.OK, {"user":{"id":session["id"],"name":session["name"],"email":session["email"]},"csrfToken":session["csrf_token"]})
            return
        if path == "/healthz":
            self.send_json(HTTPStatus.OK, {"ok":True})
            return
        if path == "/api/opportunities":
            with connect() as db:
                rows = db.execute("SELECT payload FROM opportunities ORDER BY id").fetchall()
            self.send_json(HTTPStatus.OK, {"opportunities":[json.loads(row["payload"]) for row in rows]})
            return
        if path == "/api/state":
            session = self.require_session()
            if not session: return
            with connect() as db:
                row = db.execute("SELECT payload FROM student_state WHERE user_id=?", (session["id"],)).fetchone()
            state = json.loads(row["payload"]) if row else {"saved":[],"applications":{},"checks":{},"profile":{}}
            self.send_json(HTTPStatus.OK, {"state":state})
            return
        if path == "/api/ai/matches":
            session = self.require_session()
            if not session: return
            with connect() as db:
                row = db.execute("SELECT payload FROM student_state WHERE user_id=?", (session["id"],)).fetchone()
                opp_rows = db.execute("SELECT payload FROM opportunities").fetchall()
            state = json.loads(row["payload"]) if row else {}
            profile = state.get("profile", {})
            field = str(profile.get("studyField", "")).strip().lower()
            if not field:
                self.send_json(HTTPStatus.OK, {"matches":[],"needsProfile":True})
                return
            field_tokens = set(re.findall(r"[a-z0-9]+", field)) - {"and","of","in","the"}
            matches = []
            for item in (json.loads(row["payload"]) for row in opp_rows):
                target = str(item.get("field", "")).lower()
                target_tokens = set(re.findall(r"[a-z0-9]+", target)) - {"and","of","in","the","all","faculties"}
                overlap = field_tokens & target_tokens
                broad = "all faculties" in target
                score = 45 if broad else (min(94, 55 + int(40 * len(overlap) / max(1, len(field_tokens)))) if overlap else 20)
                reasons = (["Your study area overlaps with this opportunity's listed field."] if overlap else [])
                if broad: reasons.append("The listing is open to all faculties, according to the demo data.")
                if not reasons: reasons.append("No direct study-field match was found; review the listing manually.")
                matches.append({"id":item["id"],"score":score,"reasons":reasons,"review":"This is a simple field-keyword match, not an AI eligibility decision."})
            matches.sort(key=lambda x:(-x["score"],x["id"]))
            self.send_json(HTTPStatus.OK, {"matches":matches,"needsProfile":False,"engine":"transparent-keyword-v1"})
            return
        return super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        if path in ("/api/signup", "/api/login") and not self.check_origin(): return
        try:
            data = self.read_json()
        except ValueError as exc:
            self.send_json(HTTPStatus.BAD_REQUEST, {"error":str(exc)})
            return
        if path == "/api/signup":
            name = str(data.get("name", "")).strip()[:80]
            email = str(data.get("email", "")).strip().lower()[:254]
            password = data.get("password", "")
            if len(name) < 2 or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email) or not isinstance(password, str) or len(password) < 10 or len(password) > 200:
                self.send_json(HTTPStatus.BAD_REQUEST, {"error":"Enter a name, valid email, and password of at least 10 characters."})
                return
            salt = secrets.token_bytes(16)
            hashed = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ROUNDS).hex()
            try:
                with connect() as db:
                    cur = db.execute("INSERT INTO users(name,email,password_hash,password_salt) VALUES(?,?,?,?)",
                                     (name,email,hashed,salt.hex()))
                    user_id = cur.lastrowid
                    db.execute("INSERT INTO student_state(user_id,payload) VALUES(?,?)",
                               (user_id,json.dumps({"saved":[],"applications":{},"checks":{},"profile":{"studyField":"","yearOfStudy":""}},ensure_ascii=False)))
            except sqlite3.IntegrityError:
                self.send_json(HTTPStatus.CONFLICT, {"error":"An account with that email already exists. Try signing in."})
                return
            csrf, cookie = self.create_session(user_id)
            self.send_json(HTTPStatus.CREATED, {"user":{"id":user_id,"name":name,"email":email},"csrfToken":csrf}, [("Set-Cookie",cookie)])
            return
        if path == "/api/login":
            email = str(data.get("email", "")).strip().lower()
            password = data.get("password", "")
            if not isinstance(password,str) or len(password)>200:
                self.send_json(HTTPStatus.BAD_REQUEST,{"error":"Enter your email and password."});return
            with connect() as db:
                user = db.execute("SELECT * FROM users WHERE email=?",(email,)).fetchone()
            if not user:
                # Same cost for unknown users reduces account-enumeration timing differences.
                hashlib.pbkdf2_hmac("sha256",password.encode("utf-8"),b"applyready-dummy-salt",PBKDF2_ROUNDS)
                self.send_json(HTTPStatus.UNAUTHORIZED,{"error":"Email or password is incorrect."});return
            check = hashlib.pbkdf2_hmac("sha256",password.encode("utf-8"),bytes.fromhex(user["password_salt"]),PBKDF2_ROUNDS).hex()
            if not secrets.compare_digest(check,user["password_hash"]):
                self.send_json(HTTPStatus.UNAUTHORIZED,{"error":"Email or password is incorrect."});return
            # Rotate any prior session for this browser before issuing a new opaque token.
            old = self.cookie_value()
            if old:
                with connect() as db: db.execute("DELETE FROM sessions WHERE id_hash=?",(token_hash(old),))
            csrf,cookie=self.create_session(user["id"])
            self.send_json(HTTPStatus.OK,{"user":{"id":user["id"],"name":user["name"],"email":user["email"]},"csrfToken":csrf},[("Set-Cookie",cookie)])
            return
        if path == "/api/logout":
            session=self.require_session()
            if not session:return
            if not self.check_csrf(session):return
            with connect() as db: db.execute("DELETE FROM sessions WHERE id_hash=?",(session["id_hash"],))
            expired=f"{COOKIE_NAME}=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0"+("; Secure" if COOKIE_SECURE else "")
            self.send_json(HTTPStatus.OK,{"ok":True},[("Set-Cookie",expired)])
            return
        if path == "/api/state":
            session=self.require_session()
            if not session:return
            if not self.check_csrf(session):return
            saved=data.get("saved",[]); applications=data.get("applications",{}); profile=data.get("profile",{}); checks=data.get("checks",{})
            if not isinstance(saved,list) or len(saved)>300 or not isinstance(applications,dict) or len(applications)>300 or not isinstance(profile,dict) or not isinstance(checks,dict):
                self.send_json(HTTPStatus.BAD_REQUEST,{"error":"Invalid application data."});return
            clean_saved=[x for x in saved if isinstance(x,str) and len(x)<100]
            clean_apps={}
            for key,value in applications.items():
                if not isinstance(key,str) or len(key)>100 or not isinstance(value,dict): continue
                status=value.get("status","Not started")
                if status not in ("Not started","Preparing","Ready to submit","Submitted"): status="Not started"
                docs=value.get("docs",[])
                clean_apps[key]={"status":status,"docs":[bool(x) for x in docs[:80]] if isinstance(docs,list) else []}
            clean_profile={"studyField":str(profile.get("studyField",""))[:100],"yearOfStudy":str(profile.get("yearOfStudy",""))[:30]}
            payload=json.dumps({"saved":clean_saved,"applications":clean_apps,"checks":{},"profile":clean_profile},ensure_ascii=False)
            with connect() as db:
                db.execute("INSERT INTO student_state(user_id,payload) VALUES(?,?) ON CONFLICT(user_id) DO UPDATE SET payload=excluded.payload,updated_at=CURRENT_TIMESTAMP",(session["id"],payload))
            self.send_json(HTTPStatus.OK,{"ok":True})
            return
        self.send_json(HTTPStatus.NOT_FOUND,{"error":"Not found"})

    def do_PUT(self):
        self.do_POST()

    def end_headers(self):
        self.send_header("X-Frame-Options","DENY")
        self.send_header("Referrer-Policy","same-origin")
        super().end_headers()

if __name__ == "__main__":
    initialize()
    print(f"ApplyReady SA running at http://{HOST}:{PORT}")
    print("Sample opportunity records are fictional demonstration data.")
    try:
        ThreadingHTTPServer((HOST,PORT),Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")

