const apiBase = "http://localhost:8000/api";

let nextId = 1;

async function fetchStudents() {
    const res = await fetch(`${apiBase}/students`);
    const students = await res.json();
    renderTable(students);
}

function renderTable(students) {
    const tbody = document.querySelector('#studentTable tbody');
    tbody.innerHTML = '';
    students.forEach(s => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${s.id}</td>
            <td>${s.name}</td>
            <td>${s.age}</td>
            <td>${s.grade}</td>
            <td>
                <button onclick="editStudent(${s.id})">수정</button>
                <button onclick="deleteStudent(${s.id})">삭제</button>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

async function addStudent() {
    const name = document.getElementById('name').value;
    const age = parseInt(document.getElementById('age').value, 10);
    const grade = document.getElementById('grade').value;
    if (!name || !age || !grade) return;

    const res = await fetch(`${apiBase}/students`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: nextId++, name, age, grade })
    });
    if (res.ok) {
        document.getElementById('name').value = '';
        document.getElementById('age').value = '';
        document.getElementById('grade').value = '';
        fetchStudents();
    }
}

async function deleteStudent(id) {
    await fetch(`${apiBase}/students/${id}`, { method: 'DELETE' });
    fetchStudents();
}

async function editStudent(id) {
    const name = prompt('이름을 입력하세요');
    const age = prompt('나이를 입력하세요');
    const grade = prompt('학년을 입력하세요');
    if (!name || !age || !grade) return;

    await fetch(`${apiBase}/students/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id, name, age: parseInt(age, 10), grade })
    });
    fetchStudents();
}

document.getElementById('addBtn').addEventListener('click', addStudent);

fetchStudents();
