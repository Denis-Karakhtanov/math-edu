document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".progress").forEach(el => {
      const p = el.getAttribute("data-progress") || 0;
      const bar = el.querySelector(".progress-bar");
      bar.style.width = p + "%";
    });
  });
  