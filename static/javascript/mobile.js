document.addEventListener("DOMContentLoaded", function() {
    const navToggle = document.getElementById("nav-toggle");
    const navMenu = document.getElementById("nav-menu");
  
    // Otevření a zavření menu po kliknutí na hamburger ikonu
    navToggle.addEventListener("click", function() {
      navMenu.classList.toggle("active");
    });
  
    // Zavření menu, když uživatel klikne mimo něj
    window.onclick = function(event) {
      if (!event.target.matches('#nav-toggle') && !event.target.matches('#nav-menu') && !event.target.closest('#nav-menu')) {
        navMenu.classList.remove("active");
      }
    };
  });