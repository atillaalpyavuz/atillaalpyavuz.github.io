"use strict";

// Content is rendered at build time. This file only enhances navigation.
document.documentElement.classList.add("js");
const menuButton = document.querySelector(".menu-toggle");
const nav = document.querySelector("#main-nav");
menuButton.hidden = false;

function setMenu(open) {
  menuButton.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("is-open", open);
  menuButton.querySelector("span").textContent = open ? "−" : "+";
}

menuButton.addEventListener("click", () => {
  setMenu(menuButton.getAttribute("aria-expanded") !== "true");
});
nav.addEventListener("click", (event) => {
  const anchor = event.target.closest("a");
  if (!anchor) return;
  setMenu(false);
  // Move keyboard focus into the selected section when the mobile menu closes.
  const href = anchor.getAttribute("href");
  if (!href.startsWith("#")) return;
  const section = document.querySelector(href);
  if (!section) return;
  section.setAttribute("tabindex", "-1");
  section.focus({ preventScroll: true });
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
    setMenu(false);
    menuButton.focus();
  }
});
window.matchMedia("(max-width: 680px)").addEventListener("change", () => setMenu(false));

if ("IntersectionObserver" in window) {
  const navLinks = [...nav.querySelectorAll("a")];
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      navLinks.forEach((anchor) => {
        if (anchor.hash === `#${entry.target.id}`) anchor.setAttribute("aria-current", "location");
        else anchor.removeAttribute("aria-current");
      });
    }
  }, { rootMargin: "-12% 0px -50% 0px", threshold: 0 });
  document.querySelectorAll("main > section[id]").forEach((section) => observer.observe(section));
}
