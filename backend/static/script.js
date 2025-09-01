const notesInput = document.getElementById("notes");
const micBtn = document.getElementById("mic-btn");
const status = document.getElementById("status");
const generateBtn = document.getElementById("generate-btn");
const flashcardsDiv = document.getElementById("flashcards");

// Voice Recognition
if ("SpeechRecognition" in window || "webkitSpeechRecognition" in window) {
  const SpeechRecognition =
    window.SpeechRecognition || window.webkitSpeechRecognition;
  const recognition = new SpeechRecognition();
  recognition.continuous = false;
  recognition.lang = "en-US";

  micBtn.addEventListener("click", () => {
    recognition.start();
    status.textContent = "🎤 Listening...";
    status.style.color = "blue";
  });

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    notesInput.value += transcript + " ";
    status.textContent = "✅ Done";
    status.style.color = "green";
  };

  recognition.onerror = () => {
    status.textContent = "❌ Error";
    status.style.color = "red";
  };
} else {
  micBtn.disabled = true;
  micBtn.title = "Speech not supported";
}

// Flip Flashcards
function addFlashcard(question, answer) {
  const card = document.createElement("div");
  card.className = "flashcard";
  card.innerHTML = `
    <div class="inner">
      <div class="front">${question}</div>
      <div class="back">${answer}</div>
    </div>
  `;
  card.addEventListener("click", () => {
    card.classList.toggle("flipped");
  });
  flashcardsDiv.appendChild(card);
}
