const search = document.querySelector("#search");
const status = document.querySelector("#status");
const cards = [...document.querySelectorAll("#projects article")];
function filter() {
  const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  let count = 0;
  for (const card of cards) {
    const haystack = (card.textContent + " " + (card.dataset.tags || "")).toLowerCase();
    card.hidden = !terms.every(term => haystack.includes(term));
    if (!card.hidden) count++;
  }
  if (status) status.textContent = count === 0 ? "No matching projects. Try another search." : count + (count === 1 ? " matching project" : " matching projects");
}
if (search) {
  search.addEventListener("input", filter);
  filter();
}
