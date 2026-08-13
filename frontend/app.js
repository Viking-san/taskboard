const API = "http://localhost:8000"

// Подключаем WebSocket — один раз при загрузке страницы
const ws = new WebSocket("ws://localhost:8000/ws")

ws.onmessage = (event) => {
    const data = JSON.parse(event.data)  // распарсить JSON строку в объект
    loadTasks()  // при любом событии — перезагрузить доску
}

async function loadTasks() {
    // 1. Запросить все задачи с бэкенда
    const response = await fetch(`${API}/tasks`)
    const data = await response.json()  // { tasks: [...] }
    
    // 2. Очистить все три колонки перед перерисовкой
    document.querySelectorAll(".tasks").forEach(col => col.innerHTML = "")
    
    // 3. Для каждой задачи создать карточку и положить в нужную колонку
    data.tasks.forEach(task => {
        // Найти колонку по статусу задачи (TODO, IN_PROGRESS, DONE)
        const column = document.querySelector(`[data-status="${task.status}"]`)
        
        // Создать div карточки
        const card = document.createElement("div")
        card.className = "card"
        card.textContent = task.title

        // Кнопка удаления task'и
        const deleteBtn = document.createElement("button")
        deleteBtn.textContent = "X"
        deleteBtn.onclick = () => deleteTask(task.id)
        card.appendChild(deleteBtn)
        
        // Положить карточку в колонку
        column.appendChild(card)
    })
}

// Вызвать при загрузке страницы
loadTasks()

async function createTask() {
    const title = prompt("Название задачи:")

    if (!title) return

    await fetch(`${API}/tasks`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({title: title, status: "TODO"})
    })
}

async function deleteTask(taskId) {
    const response = await fetch(`${API}/tasks/${taskId}`, {
        method: "DELETE",
    })

    if (!response.ok) {
        console.log("Задача не найдена")
        return
    }
}
