# Gradebook Management System
Ky është një projekt për menaxhimin e notave të studentëve i ndërtuar me Python.

## Si të instalohet
1. Krijoni ambientin virtual: `python -m venv venv`
2. Aktivizoni venv: `source venv/bin/activate` (ose `venv\Scripts\activate` në Windows)

## Përdorimi
1. Mbushni të dhënat: `python scripts/seed.py`
2. Listoni studentët: `python main.py list students`
3. Llogaritni GPA: `python main.py gpa --student-id 1`

## Design Decisions
- **Modularity:** Projekti është i ndarë në paketa (models, service, storage).
- **Persistence:** Të dhënat ruhen në formatin JSON.
- **Logging:** Çdo veprim regjistrohet në `logs/app.log`.