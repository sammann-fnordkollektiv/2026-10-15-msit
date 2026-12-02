# Container Security – Überblick

## 1. Least Privilege & `USER`

- Standard: Container-Prozess läuft oft als **root** (UID 0).
- Risiko: Kompromittierte App = Admin-Rechte im Container, höheres Risiko bei Breakouts.
- Ziel: **Least privilege** – Prozess bekommt nur die Rechte, die er wirklich braucht.

**Beispiel im Dockerfile:**

```dockerfile
RUN groupadd -r appuser && useradd -r -g appuser appuser
RUN chown -R appuser:appuser /app
USER appuser
chown zuerst als root, dann USER appuser.
Alles nach USER (inkl. CMD) läuft als unprivilegierter User.
2. CVEs & Image-Scanning
CVE (Common Vulnerabilities and Exposures):

Öffentliche IDs für bekannte Sicherheitslücken.
Beispiel: CVE-2023-12345.
Image-Scanning:

Scanner liest:
Base-Image (z.B. debian, alpine)
OS-Pakete
Sprach-Libs (npm, pip, …)
Abgleich mit einer CVE-Datenbank.

Wichtige Punkte:


Ein Fund heißt: Vulnerability vorhanden, nicht “schon exploitert”.
Reaktion:
Base-Image / Pakete updaten.
Image neu bauen.
Erneut scannen.
Wenn kein Fix existiert:
Risiko einschätzen.
Alternative Images/Versionen prüfen.
Mitigations: Non-root, Network-Limits, Read-only FS, kleinere Images.
3. Image-Tags pinnen
Schlecht (beweglich):

Dockerfile
FROM node:18
FROM python:3.11
FROM mycorp/myapp:latest
Besser (gepinnt):

Dockerfile
FROM node:18.19.0
FROM python:3.11.6
FROM mycorp/myapp:1.4.3
Vorteile:


Reproduzierbare Builds – gleicher Dockerfile → gleiche Basisversion.
Auditierbarkeit – du weißt später genau, welche Version im Einsatz war.
CVE-Tracking – klar nachvollziehbar, welche Version betroffen ist.
4. Runtime-Image minimieren (Multi-Stage)
Problem:


Einfache Dockerfiles packen alles in ein Image:
Compiler
Build-Tools
npm/pip/…-Dev-Tools
Shells / Debug-Tools

→ Mehr Angriffsfläche, mehr CVEs.


Besser: Multi-Stage-Build:


Builder-Stage: mit allen Tools.
Runtime-Stage: nur das Nötigste.

Effekt:


Kleineres Image.
Weniger potenzielle Angriffsvektoren.
Weniger Pakete, die CVEs mitbringen können.
5. Read-only Filesystem
Idee:



Standardmäßig alles read-only, nur gezielte Pfade schreibbar.



Start mit read-only:

Bash
docker run --read-only myapp:1.0
Gezielte, schreibbare Verzeichnisse (per Volume):

Bash
docker run --read-only \
  -v /host/tmp/myapp:/tmp \
  -v /host/logs/myapp:/app/logs \
  myapp:1.0
Typische schreibbare Pfade:


/tmp – Temp-Dateien.
Log-Verzeichnis – z.B. /app/logs oder /var/log/app.
Datenverzeichnisse (Uploads, Caches, …).

Nutzen:


Angreifer können nicht einfach Dateien im Image-Bereich überschreiben.
Persistente Manipulation wird schwerer.
6. Secrets nicht ins Image / Dockerfile
Schlechte Beispiele:

Dockerfile
# ❌ Niemals so:
ENV DB_PASSWORD=SuperSecretPassword123
COPY .env /app/.env  # wenn echte Secrets drin sind
Risiken:


Secrets landen in:
Image-Layern
docker history
Registry / Scanner-Ausgaben
Git-Repo (wenn .env committed wird)

Besseres Muster (lokal):


Dockerfile ohne echte Secrets:
Dockerfile
FROM node:18.19.0
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
# nur unkritische Defaults / Platzhalter
ENV DB_USER=appuser
ENV DB_HOST=db
Lokale .env / .env-runtime (nicht in Git):
Env
DB_PASSWORD=meinGeheimesPasswort
Start:
Bash
docker run --env-file .env-runtime myapp:1.0
Backup/Version der Secrets:
Passwortmanager
Secret-Store
verschlüsselte Datei
nicht über Git-Historie.
7. Zusammenspiel der Maßnahmen
Ein gehärteter Ansatz kombiniert:


USER & Rechte

Non-root-User, richtige Ownership (chown), minimaler Zugriff.
Pinned Tags & Scans

Konkrete Versionen statt latest.
Regelmäßige Vulnerability-Scans + Patch/Rebuild.
Kleines Runtime-Image

Multi-Stage-Builds.
Keine unnötigen Tools im finalen Image.
Read-only FS

--read-only plus klar definierte, schreibbare Volumes.
Saubere Secret-Strategie

Keine Secrets in Dockerfile/Layer/Git.
Secrets erst zur Laufzeit injizieren (Env-File, Orchestrator, Secret-Store).
