const noteInput = document.getElementById("noteInput");
const saveBtn = document.getElementById("saveBtn");
const notesList = document.getElementById("notesList");
const message = document.getElementById("message");

async function loadNotes() {
  const response = await fetch("/api/notes");
  const notes = await response.json();

  notesList.innerHTML = "";

  if (notes.length === 0) {
    const emptyItem = document.createElement("li");
    emptyItem.className = "empty";
    emptyItem.textContent = "No notes yet.";
    notesList.appendChild(emptyItem);
    return;
  }

  notes.forEach((note) => {
    const item = document.createElement("li");
    item.textContent = note.content;
    notesList.appendChild(item);
  });
}

async function saveNote() {
  const content = noteInput.value.trim();

  if (!content) {
    message.textContent = "Please enter a note.";
    return;
  }

  await fetch("/api/notes", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ content })
  });

  noteInput.value = "";
  message.textContent = "Note saved successfully.";
  await loadNotes();
}

saveBtn.addEventListener("click", saveNote);

noteInput.addEventListener("keydown", (event) => {
  if (event.ctrlKey && event.key === "Enter") {
    saveNote();
  }
});

loadNotes();
