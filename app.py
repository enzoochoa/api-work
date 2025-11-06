from fastapi import FastAPI, HTTPException, Form
from db import connect_db

app = FastAPI(title="trabajo1 - API de estudiantes")

@app.get("/students")
def get_students():
    conn = connect_db()
    rows = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return [dict(r) for r in rows]

@app.get("/student/{student_id}")
def get_student(student_id: int):
    conn = connect_db()
    row = conn.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()
    conn.close()
    if row:
        return dict(row)
    raise HTTPException(status_code=404, detail="Estudiante no encontrado")

@app.post("/students")
def create_student(firstname: str = Form(...), lastname: str = Form(...),
                   gender: str = Form(...), age: int = Form(...)):
    conn = connect_db()
    conn.execute(
        "INSERT INTO students (firstname, lastname, gender, age) VALUES (?, ?, ?, ?)",
        (firstname, lastname, gender, age)
    )
    conn.commit()
    conn.close()
    return {"message": "Estudiante creado correctamente"}

@app.put("/student/{student_id}")
def update_student(student_id: int, firstname: str = Form(...), lastname: str = Form(...),
                   gender: str = Form(...), age: int = Form(...)):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students SET firstname=?, lastname=?, gender=?, age=? WHERE id=?",
        (firstname, lastname, gender, age, student_id)
    )
    conn.commit()
    updated = cur.rowcount
    conn.close()
    if updated == 0:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return {"message": "Estudiante actualizado correctamente"}

@app.delete("/student/{student_id}")
def delete_student(student_id: int):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return {"message": "Estudiante eliminado correctamente"}
