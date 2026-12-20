const button = document.getElementById("cheburek-button");
const result = document.getElementById("cheburek-result");

button.onclick = async function () {
  const response = await fetch("/api/cheburek", { method: "POST" });
  const data = await response.json();
  result.textContent = "Создан пользователь: " + data.name;
};
