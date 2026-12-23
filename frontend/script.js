const boardEl = document.getElementById("board");
const statusEl = document.getElementById("status");
const errorEl = document.getElementById("error");
const resetBtn = document.getElementById("reset");
const modeEl = document.getElementById("mode");

async function api(path, options = {}) {
  const res = await fetch(path, options);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Request failed");
  return data;
}

function render(state) {
  boardEl.innerHTML = "";
  const gameOver = state.status !== "in_progress";

  state.board.forEach((rowCells, r) => {
    rowCells.forEach((value, c) => {
      const btn = document.createElement("button");
      btn.className = "cell " + value.toLowerCase();
      btn.textContent = value;
      btn.dataset.row = r;
      btn.dataset.col = c;
      btn.disabled = value !== "" || gameOver;
      btn.setAttribute("aria-label", `Row ${r + 1}, column ${c + 1}`);
      boardEl.appendChild(btn);
    });
  });

  if (state.status === "won") {
    statusEl.textContent = `Player ${state.winner} wins!`;
  } else if (state.status === "draw") {
    statusEl.textContent = "It's a draw.";
  } else {
    statusEl.textContent = `Player ${state.current_player}'s turn`;
  }
}

async function loadState() {
  try {
    render(await api("/api/state"));
  } catch (err) {
    errorEl.textContent = err.message;
  }
}

async function newGame() {
  errorEl.textContent = "";
  try {
    render(await api("/api/reset", { method: "POST" }));
  } catch (err) {
    errorEl.textContent = err.message;
  }
}

boardEl.addEventListener("click", async (event) => {
  const cell = event.target.closest(".cell");
  if (!cell) return;
  errorEl.textContent = "";
  try {
    let state = await api("/api/move", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        row: Number(cell.dataset.row),
        col: Number(cell.dataset.col),
      }),
    });
    render(state);

    if (modeEl.value === "bot" && state.status === "in_progress") {
      state = await api("/api/ai-move", { method: "POST" });
      render(state);
    }
  } catch (err) {
    errorEl.textContent = err.message;
  }
});

resetBtn.addEventListener("click", newGame);
modeEl.addEventListener("change", newGame);  

loadState();