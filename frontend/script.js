const API_URL = "http://127.0.0.1:8000";

function loadTasks() {
    fetch(`${API_URL}/tasks`)
        .then(res => res.json())
        .then(tasks => {
            const list = document.getElementById("taskList");
            list.innerHTML = "";

            tasks.forEach(task => {
                const li = document.createElement("li");
                li.className = task.completed ? "completed" : "";

                li.innerHTML = `
                    <span>${task.title}</span>
                    <div class="task-buttons">
                        <button class="toggle" onclick="toggleTask(${task.id})">✓</button>
                        <button onclick="deleteTask(${task.id})">✕</button>
                    </div>
                `;
                list.appendChild(li);
            });
        });
}

function addTask() {
    const input = document.getElementById("taskInput");
    const title = input.value.trim();
    if (!title) return;

    fetch(`${API_URL}/tasks?title=${title}`, {
        method: "POST"
    }).then(() => {
        input.value = "";
        loadTasks();
    });
}

function toggleTask(id) {
    fetch(`${API_URL}/tasks/${id}`, {
        method: "PUT"
    }).then(loadTasks);
}

function deleteTask(id) {
    fetch(`${API_URL}/tasks/${id}`, {
        method: "DELETE"
    }).then(loadTasks);
}

loadTasks();
