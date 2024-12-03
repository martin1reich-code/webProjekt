function servisBar() {
    document.getElementById("servis_slider").classList.toggle("visible");
  }
  document.addEventListener("DOMContentLoaded", () => {
    const flashMessages = document.getElementById("flash-messages");
    if (flashMessages) {
      setTimeout(() => {
        flashMessages.style.display = "none";
      }, 8000);
    }
  });