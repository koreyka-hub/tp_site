const button = document.getElementById("lol-button");
const result = document.getElementById("lol-result");

button.onclick = async function () {
  const response = await fetch("/api/lol");
  const people = await response.json();
  result.textContent = people[0].name + ", " + people[1].name + ", " + people[2].name;
};
