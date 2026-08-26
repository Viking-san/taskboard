const API = "http://localhost:8000"

// WebSocket — подключается один раз при загрузке страницы
// и слушает события от сервера (создание, обновление, удаление задач)
const ws = new WebSocket("ws://localhost:8000/ws")

ws.onmessage = (event) => {
    const data = JSON.parse(event.data)
    loadTasks()
}

// Загружает все задачи с бэкенда и отрисовывает их по колонкам
async function loadTasks() {
    const response = await fetch(`${API}/tasks`)
    const data = await response.json()  // { tasks: [...] }

    // Очищаем колонки и вешаем обработчики drag and drop
    document.querySelectorAll(".tasks").forEach(col => {
        col.innerHTML = ""

        // Разрешаем drop на колонку (без этого браузер запрещает по умолчанию)
        col.ondragover = (e) => e.preventDefault()

        // Когда карточку бросают в колонку — обновляем статус задачи
        col.ondrop = async (e) => {
            e.stopPropagation()
            const taskId = e.dataTransfer.getData("taskId")
            const newStatus = col.dataset.status

            await fetch(`${API}/tasks/${taskId}`, {
                method: "PATCH",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ status: newStatus })
            })
        }
    })

    // Создаём карточку для каждой задачи и кладём в нужную колонку
    data.tasks.forEach(task => {
        const column = document.querySelector(`[data-status="${task.status}"]`)

        const card = document.createElement("div")
        card.className = "card"
        card.textContent = task.title
        card.draggable = true

        // При начале перетаскивания сохраняем ID задачи
        card.ondragstart = (e) => e.dataTransfer.setData("taskId", task.id)

        const deleteBtn = document.createElement("button")
        deleteBtn.textContent = "X"
        deleteBtn.onclick = () => deleteTask(task.id)
        card.appendChild(deleteBtn)

        column.appendChild(card)
    })
}

// Создаёт новую задачу через prompt и отправляет на бэкенд
async function createTask() {
    const title = prompt("Название задачи:")
    if (!title) return

    await fetch(`${API}/tasks`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: title, status: "TODO" })
    })
}

// Удаляет задачу по ID
async function deleteTask(taskId) {
    const response = await fetch(`${API}/tasks/${taskId}`, {
        method: "DELETE"
    })

    if (!response.ok) {
        console.log("Задача не найдена")
    }
}

// Загружаем доску при старте
loadTasks()