(() => {
  const form = document.querySelector("[data-hall]");
  if (!form) return;
  const range = form.querySelector('[name="guests"]');
  const layer = form.querySelector("[data-hall-tables]");
  const ns = "http://www.w3.org/2000/svg";
  const draw = () => {
    const guests = Number(range.value);
    const tables = Math.ceil(guests / 10);
    form.querySelector("[data-hall-n]").textContent = guests;
    const room = guests > 120 ? "Katta zal" : "Kichik zal";
    form.querySelector("[data-hall-room]").textContent = `${room} mos keladi.`;
    form.querySelector("[data-hall-tables-n]").textContent = `${tables} ta dumaloq stol, har birida 10 kishi.`;
    form.querySelector("[data-hall-type]").value = room;
    layer.replaceChildren();
    const cols = Math.min(10, Math.ceil(Math.sqrt(tables * 2.2)));
    const rows = Math.ceil(tables / cols);
    const r = Math.min(13, 150 / rows / 2.4, 360 / cols / 2.6);
    for (let i = 0; i < tables; i += 1) {
      const c = document.createElementNS(ns, "circle");
      const col = i % cols, row = Math.floor(i / cols);
      c.setAttribute("cx", 20 + (col + 0.5) * (360 / cols));
      c.setAttribute("cy", 50 + (row + 0.5) * (176 / rows));
      c.setAttribute("r", r);
      layer.append(c);
    }
  };
  range.addEventListener("input", draw);
  draw();
})();
