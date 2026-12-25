export function startMotion() {
  "use strict";

  const motionPreference = matchMedia("(prefers-reduced-motion: reduce)");
  const finePointer = matchMedia("(hover: hover) and (pointer: fine)");
  const flow = document.getElementById("flow");
  const pen = flow.getContext("2d");
  const hero = flow.parentElement;
  let visible = false;
  let frame;
  let pointer = 0.5;
  let focusPoint = 0.5;

  // Keep the ribbons behind the example, with a shared bend that follows the pointer.
  function paintFlow(now) {
    const width = flow.clientWidth;
    const height = flow.clientHeight;
    const time = now / 1000;
    focusPoint += (pointer - focusPoint) * 0.06;
    pen.clearRect(0, 0, width, height);
    const ink = pen.createLinearGradient(0, 0, width, 0);
    ink.addColorStop(0, "rgba(204, 14, 50, 0)");
    ink.addColorStop(0.35, "rgba(204, 14, 50, .26)");
    ink.addColorStop(0.76, "rgba(222, 26, 57, .55)");
    ink.addColorStop(1, "rgba(204, 14, 50, 0)");
    pen.strokeStyle = ink;
    pen.lineWidth = 1;
    for (let strand = 0; strand < 19; strand++) {
      const offset = strand / 18;
      const phase = time * 0.85 + offset * 2.6;
      function ordinate(x) {
        const bend = Math.sin(x * 7 - phase) * 0.09;
        const swell = Math.exp(-((x - focusPoint) ** 2) * 25);
        return height * (0.62 + bend + offset * 0.2 - swell * (0.28 + 0.09 * Math.sin(phase)));
      }
      pen.beginPath();
      for (let x = 0; x <= width; x += 5) pen.lineTo(x, ordinate(x / width));
      pen.stroke();
      if (strand % 4 === 0) {
        const x = (time * 0.13 + offset) % 1;
        pen.beginPath();
        pen.arc(width * x, ordinate(x), 2.3, 0, Math.PI * 2);
        pen.fillStyle = ink;
        pen.fill();
      }
    }
    frame = requestAnimationFrame(paintFlow);
  }

  function syncFlow() {
    cancelAnimationFrame(frame);
    if (!visible || document.hidden || motionPreference.matches) return;
    const scale = Math.min(devicePixelRatio, 2);
    flow.width = Math.round(flow.clientWidth * scale);
    flow.height = Math.round(flow.clientHeight * scale);
    pen.setTransform(scale, 0, 0, scale, 0, 0);
    frame = requestAnimationFrame(paintFlow);
  }

  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    syncFlow();
  }).observe(hero);
  new ResizeObserver(syncFlow).observe(flow);
  document.addEventListener("visibilitychange", syncFlow);
  motionPreference.addEventListener("change", syncFlow);

  hero.addEventListener("pointermove", (event) => {
    if (!finePointer.matches || motionPreference.matches) return;
    const box = hero.getBoundingClientRect();
    pointer = (event.clientX - box.left) / box.width;
  });
  hero.addEventListener("pointerleave", () => {
    pointer = 0.5;
  });

  const exampleCard = hero.querySelector(".sample");
  exampleCard.addEventListener("pointermove", (event) => {
    if (!finePointer.matches || motionPreference.matches) return;
    const box = exampleCard.getBoundingClientRect();
    const x = (event.clientX - box.left) / box.width - 0.5;
    const y = (event.clientY - box.top) / box.height - 0.5;
    exampleCard.style.setProperty("--tilt-x", -y * 8 + "deg");
    exampleCard.style.setProperty("--tilt-y", x * 9 + "deg");
  });
  exampleCard.addEventListener("pointerleave", () => {
    exampleCard.style.removeProperty("--tilt-x");
    exampleCard.style.removeProperty("--tilt-y");
  });

  let ripple;
  motionPreference.addEventListener("change", () => ripple?.cancel());
  document.addEventListener("pointerdown", (event) => {
    const button = event.target.closest(".primary");
    if (!button || button.disabled || motionPreference.matches) return;
    const box = button.getBoundingClientRect();
    button.style.setProperty("--press-x", event.clientX - box.left + "px");
    button.style.setProperty("--press-y", event.clientY - box.top + "px");
    ripple?.cancel();
    ripple = button.animate(
      [
        { transform: "scale(.03)", opacity: 0.7 },
        { transform: "scale(.65)", opacity: 0.25, offset: 0.6 },
        { transform: "scale(1)", opacity: 0 },
      ],
      { duration: 520, pseudoElement: "::before", easing: "ease-out" },
    );
  });
}
