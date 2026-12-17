// Client-side check of the upload form; loaded by the upload page.
const UPLOAD_LIMIT_MB = 25;

document.querySelector("input[type=file]").addEventListener("change", (event) => {
  const file = event.target.files[0];
  if (file && file.size > UPLOAD_LIMIT_MB * 1024 * 1024) {
    event.target.setCustomValidity(`File larger than ${UPLOAD_LIMIT_MB} MB`);
  } else {
    event.target.setCustomValidity("");
  }
});
