import aiosqlite
from models import TaskCreate, TaskUpdate

DATABASE_URL = "taskboard.db"

async def init_db():
    async with aiosqlite.connect(DATABASE_URL) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                status TEXT DEFAULT 'TODO',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def get_tasks_db():
    async with aiosqlite.connect(DATABASE_URL) as db:
        db.row_factory = aiosqlite.Row  # чтобы строки были как словари
        cursor = await db.execute("SELECT * FROM tasks")
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]
    

async def post_task_db(task):
    async with aiosqlite.connect(DATABASE_URL) as db:
        cursor = await db.execute("""INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)""", (task.title, task.description, task.status))
        if cursor.rowcount > 0:
            await db.commit()
            return True
        else:
            return False


async def get_task_db_by_id(task_id):
    async with aiosqlite.connect(DATABASE_URL) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM tasks WHERE id = ?", (task_id, ))
        result = await cursor.fetchone()
        if result:
            return dict(result)
        else:
            return None
        

async def del_task_db_by_id(task_id):
    async with aiosqlite.connect(DATABASE_URL) as db:
        cursor = await db.execute("DELETE FROM tasks WHERE id = ?", (task_id, ))
        if cursor.rowcount > 0:
            await db.commit()
            return True
        else:
            return False
        

async def upd_task_db(task_id, task_data):
    fields = task_data.model_dump(exclude_none=True)
    if not fields:
        return False
    
    set_clause = ", ".join(f"{key} = ?" for key in fields)
    values = list(fields.values()) + [task_id]

    async with aiosqlite.connect(DATABASE_URL) as db:
        cursor = await db.execute(f"UPDATE tasks SET {set_clause} WHERE id = ?", values)
        if cursor.rowcount > 0:
            await db.commit()
            return True
        return False