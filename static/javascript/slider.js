function servisBar() {
    const slider = document.getElementById("servis_slider");

    // Přepnutí viditelnosti slideru
    if (slider.style.display === "none") {
      slider.style.display = "block"; // Zobrazit
    } else {
      slider.style.display = "none"; // Skrýt
    }
  }