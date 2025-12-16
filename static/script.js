const textarea = document.getElementById("emailInput");
const wordCount = document.getElementById("wordCount");
const resultBox = document.getElementById("resultBox");

textarea.addEventListener("input", () => {
    let words = textarea.value.trim().split(/\s+/).filter(w => w.length > 0);
    wordCount.textContent = "Words: " + words.length;
});

function checkSpam() {
    let text = textarea.value.trim();

    if (text.length < 5) {
        alert("Please paste at least one sentence.");
        return;
    }

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: text })
    })
    .then(res => res.json())
    .then(data => {
        resultBox.classList.remove("hidden");
        if (data.result === "spam") {
            resultBox.textContent = "🚫 SPAM DETECTED!";
            resultBox.className = "result spam";
        } else {
            resultBox.textContent = "✔️ Not Spam";
            resultBox.className = "result not-spam";
        }
    });
}
