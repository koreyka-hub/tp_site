const button = document.getElementById("kek-button");
const result = document.getElementById("kek-result");

button.onclick = async function () {
  const response = await fetch("/api/kek");
  const data = await response.json();
  result.textContent = data.phrase;
};
