/* Reusable retrieval-practice quiz widget for Algorithm Design Lab */
(function () {
  function initQuiz(container) {
    const raw = container.getAttribute("data-questions");
    if (!raw) return;

    let questions;
    try {
      questions = JSON.parse(raw);
    } catch (err) {
      container.textContent = "Quiz data failed to parse.";
      return;
    }

    const state = {
      answered: new Array(questions.length).fill(false),
      correct: new Array(questions.length).fill(false),
    };

    const summaryEl = document.createElement("div");
    summaryEl.className = "quiz-summary";

    const scoreEl = document.createElement("span");
    const resetBtn = document.createElement("button");
    resetBtn.type = "button";
    resetBtn.className = "quiz-reset";
    resetBtn.textContent = "Reset quiz";
    summaryEl.appendChild(scoreEl);
    summaryEl.appendChild(resetBtn);

    function updateSummary() {
      const done = state.answered.filter(Boolean).length;
      const right = state.correct.filter(Boolean).length;
      scoreEl.textContent =
        done === 0
          ? `0 / ${questions.length} answered — recall from memory before checking.`
          : `Score: ${right} / ${questions.length} (${done} answered)`;
    }

    function render() {
      container.innerHTML = "";
      state.answered.fill(false);
      state.correct.fill(false);

      questions.forEach((q, qIdx) => {
        const card = document.createElement("div");
        card.className = "quiz-card";

        const prompt = document.createElement("p");
        prompt.className = "quiz-prompt";
        prompt.innerHTML = `${qIdx + 1}. ${q.prompt}`;
        card.appendChild(prompt);

        const optionsWrap = document.createElement("div");
        optionsWrap.className = "quiz-options";

        const feedback = document.createElement("div");
        feedback.className = "quiz-feedback";
        feedback.setAttribute("aria-live", "polite");

        q.options.forEach((optText, optIdx) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "quiz-option";
          btn.textContent = optText;

          btn.addEventListener("click", () => {
            if (state.answered[qIdx]) return;
            state.answered[qIdx] = true;

            const isCorrect = optIdx === q.answer;
            state.correct[qIdx] = isCorrect;

            const allBtns = optionsWrap.querySelectorAll("button.quiz-option");
            allBtns.forEach((b, idx) => {
              b.disabled = true;
              if (idx === q.answer) b.classList.add("correct");
              if (idx === optIdx && !isCorrect) b.classList.add("incorrect");
            });

            feedback.className = `quiz-feedback ${isCorrect ? "ok" : "bad"}`;
            feedback.innerHTML = isCorrect
              ? `<strong>Correct.</strong> ${q.explanation}`
              : `<strong>Not quite.</strong> ${q.explanation}`;

            updateSummary();
          });

          optionsWrap.appendChild(btn);
        });

        card.appendChild(optionsWrap);
        card.appendChild(feedback);
        container.appendChild(card);
      });

      container.appendChild(summaryEl);
      updateSummary();
    }

    resetBtn.addEventListener("click", render);
    render();
  }

  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".quiz-container[data-questions]").forEach(initQuiz);
  });
})();
