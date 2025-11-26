document.addEventListener("DOMContentLoaded", () => {
    const gradeModal = document.getElementById("gradeModal");
    gradeModal.addEventListener("show.bs.modal", event => {
      const button = event.relatedTarget;
      const submissionId = button.getAttribute("data-submission");
      const answerJson = button.getAttribute("data-answer");
      const maxScore = button.getAttribute("data-maxscore");
  
      // подставляем текст ответа
      const answerText = document.getElementById("answerText");
      try {
        // если JSON-строка
        const obj = JSON.parse(answerJson);
        answerText.textContent = JSON.stringify(obj, null, 2);
      } catch {
        answerText.textContent = answerJson;
      }
  
      // на форме — правильный action
      const form = document.getElementById("gradeForm");
      form.action = `/submissions/${submissionId}/grade/`;
  
      // лимит баллов
      document.getElementById("id_score").setAttribute("max", maxScore);
      document.getElementById("maxScoreDisplay").textContent = maxScore;
  
      // сброс полей
      form.querySelector("#id_score").value = "";
      form.querySelector("#id_feedback").value = "";
    });
  });
  