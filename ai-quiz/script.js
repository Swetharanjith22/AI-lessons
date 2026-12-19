
let totalQuizzes = 0;
let totalQuestions = 0;
let latestScore = 0;

function startQuiz() {
    const topic = document.getElementById("topic").value.trim();

    if (topic === "") {
        alert("Please enter a topic!");
        return;
    }

    document.getElementById("quizArea").innerHTML = `
        <h3 style="margin-top:25px;">
            Your selected topic: ${topic}
        </h3>
        <p style="margin-top:10px;">
            Quiz generation will be connected to Gemini AI in the next step.
        </p>
    `;
}
