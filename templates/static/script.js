async function loadTasks() {
    const res = await fetch("/api/tasks");
    const tasks = await res.json();

    const list = document.getElementById("taskList");
    list.innerHTML = "";

    tasks.forEach(t => {
        const li = document.createElement("li");

        li.innerHTML = `
            ${t.title} - ${t.done ? "✔" : "❌"}
            <button onclick="toggleDone(${t.id}, ${t.done})">Concluir</button>
            <button onclick="deleteTask(${t.id})">Excluir</button>
        `;

        list.appendChild(li);
    });
}

async function addTask() {
    const title = document.getElementById("taskInput").value;

    await fetch("/api/tasks", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({title})
    });

    loadTasks();
}

async function toggleDone(id, done) {
    await fetch(`/api/tasks/${id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({done: !done})
    });

    loadTasks();
}

async function deleteTask(id) {
    await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    loadTasks();
}

loadTasks();
