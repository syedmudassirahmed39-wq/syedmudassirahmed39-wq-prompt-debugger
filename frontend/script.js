let history = [];

async function generatePrompt() {
  const prompt = document.getElementById("prompt").value;
  const output = document.getElementById("output");
  const loader = document.getElementById("loader");
  const copyBtn = document.getElementById("copyBtn");
  const copyStatus = document.getElementById("copyStatus");

  if (!prompt.trim()) {
    alert("Please enter a prompt");
    return;
  }

  loader.classList.remove("hidden");
  output.textContent = "";
  copyBtn.classList.add("hidden");
  copyStatus.textContent = "";

  const res = await fetch("/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt })
  });

  const data = await res.json();
  loader.classList.add("hidden");

  typeEffect(output, data.result);
  copyBtn.classList.remove("hidden");
  addHistory(prompt);
}

function typeEffect(el, text) {
  el.textContent = "";
  let i = 0;
  const timer = setInterval(() => {
    el.textContent += text.charAt(i);
    i++;
    if (i >= text.length) clearInterval(timer);
  }, 10);
}

function copyPrompt() {
  navigator.clipboard.writeText(document.getElementById("output").textContent);
  document.getElementById("copyStatus").textContent = "✅ Copied!";
}

function addHistory(text) {
  history.unshift(text);
  history = history.slice(0, 10);

  const list = document.getElementById("historyList");
  list.innerHTML = "";
  history.forEach(h => {
    const li = document.createElement("li");
    li.textContent = h;
    li.onclick = () => {
      document.getElementById("prompt").value = h;
    };
    list.appendChild(li);
  });
}
