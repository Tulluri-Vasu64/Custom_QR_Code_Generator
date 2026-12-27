document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("qrForm");
  const data = document.getElementById("data");
  if (form) {
    form.addEventListener("submit", (event) => {
      if (!data.value.trim()) {
        event.preventDefault();
        data.focus();
        alert("Please enter text or a URL before generating a QR code.");
      }
    });
  }
});
