(() => {
  "use strict";

  const body = document.body;
  const siteHeader = document.querySelector(".site-header");
  const navShell = siteHeader?.querySelector(".nav-shell");
  const menuToggle = document.querySelector(".menu-toggle");
  const menuLabel = menuToggle?.querySelector(".menu-toggle-label");
  const navLinks = document.querySelector(".nav-links");
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const mobileView = matchMedia("(max-width: 680px)");
  body.classList.add("js-ready");
  if (siteHeader) requestAnimationFrame(() => siteHeader.classList.add("is-visible"));

  // One pill that glides between nav links; rests on the current page at rest.
  const indicatorItems = navLinks ? [...navLinks.querySelectorAll("a:not(.nav-contact)")] : [];
  const activeLink = navLinks?.querySelector('a[aria-current="page"]') || null;
  let hoveredLink = null;

  const moveIndicator = (link, visible = true) => {
    if (!navLinks) return;
    if (!link) {
      navLinks.style.setProperty("--ind-o", "0");
      return;
    }
    const parent = navLinks.getBoundingClientRect();
    const rect = link.getBoundingClientRect();
    navLinks.style.setProperty("--ind-x", `${(rect.left - parent.left).toFixed(1)}px`);
    navLinks.style.setProperty("--ind-w", `${rect.width.toFixed(1)}px`);
    navLinks.style.setProperty("--ind-o", visible && !mobileView.matches ? "1" : "0");
  };

  const syncIndicator = () => moveIndicator(hoveredLink || activeLink, Boolean(hoveredLink || activeLink));

  indicatorItems.forEach(link => {
    const activate = e => {
      if (mobileView.matches || e.pointerType === "touch") return;
      hoveredLink = link;
      moveIndicator(link);
    };
    link.addEventListener("pointerenter", activate);
    link.addEventListener("focus", () => activate({}));
  });

  navLinks?.addEventListener("pointerleave", () => {
    hoveredLink = null;
    syncIndicator();
  });
  navLinks?.addEventListener("focusout", e => {
    if (!navLinks.contains(e.relatedTarget)) {
      hoveredLink = null;
      syncIndicator();
    }
  });

  // Keep the pill aligned while the capsule morphs, the viewport resizes, or fonts load.
  if (navLinks && "ResizeObserver" in window) {
    const ro = new ResizeObserver(syncIndicator);
    ro.observe(navLinks);
    indicatorItems.forEach(link => ro.observe(link));
  }
  document.fonts?.ready.then(syncIndicator);
  syncIndicator();

  // One delegated, rAF-throttled cursor spotlight for every glass control.
  const finePointer = matchMedia("(hover: hover) and (pointer: fine)");
  const spotTarget = ".nav-shell, .hero .social-link, .btn, .menu-toggle, .v2 .filters button, .v2 .burger, .v2 .pager a, .v2 .rail a, .v2 .foot-social a, .v2 .social";
  if (!reducedMotion.matches) {
    let pending = false;
    let active = null;
    let mx = 50;
    let my = 50;
    document.addEventListener("pointermove", e => {
      if (e.pointerType === "touch" || mobileView.matches || !finePointer.matches) return;
      const el = e.target.closest?.(spotTarget);
      if (!el) { active = null; return; }
      const r = el.getBoundingClientRect();
      mx = ((e.clientX - r.left) / r.width) * 100;
      my = ((e.clientY - r.top) / r.height) * 100;
      active = el;
      if (pending) return;
      pending = true;
      requestAnimationFrame(() => {
        if (active) {
          active.style.setProperty("--mx", `${mx.toFixed(1)}%`);
          active.style.setProperty("--my", `${my.toFixed(1)}%`);
        }
        pending = false;
      });
    }, { passive: true });
  }
  navShell?.addEventListener("pointerleave", () => {
    navShell.style.setProperty("--mx", "50%");
    navShell.style.setProperty("--my", "0%");
  });

  // Gliding halo behind the hero social rail, echoing the navbar's sliding pill.
  const socialRail = document.querySelector(".hero .socials");
  const socialLinks = socialRail ? [...socialRail.querySelectorAll(".social-link")] : [];
  let hoveredSocial = null;

  const moveSocialHalo = link => {
    if (!socialRail) return;
    if (!link) {
      socialRail.style.setProperty("--social-ind-o", "0");
      return;
    }
    const parent = socialRail.getBoundingClientRect();
    const rect = link.getBoundingClientRect();
    socialRail.style.setProperty("--social-ind-y", `${(rect.top - parent.top).toFixed(1)}px`);
    socialRail.style.setProperty("--social-ind-h", `${rect.height.toFixed(1)}px`);
    socialRail.style.setProperty("--social-ind-o", "1");
  };

  socialLinks.forEach(link => {
    const activate = e => {
      if (!finePointer.matches || e.pointerType === "touch") return;
      hoveredSocial = link;
      moveSocialHalo(link);
    };
    link.addEventListener("pointerenter", activate);
    link.addEventListener("focus", () => activate({}));
  });
  socialRail?.addEventListener("pointerleave", () => {
    hoveredSocial = null;
    moveSocialHalo(null);
  });
  socialRail?.addEventListener("focusout", e => {
    if (!socialRail.contains(e.relatedTarget)) {
      hoveredSocial = null;
      moveSocialHalo(null);
    }
  });
  if (socialRail && "ResizeObserver" in window) {
    const ro = new ResizeObserver(() => {
      if (hoveredSocial) moveSocialHalo(hoveredSocial);
    });
    ro.observe(socialRail);
    socialLinks.forEach(link => ro.observe(link));
  }

  // Velocity-aware scroll: hide on scroll down, reveal on scroll up, morph on scroll.
  let lastY = window.scrollY;
  let lastDir = 0;
  let distance = 0;
  let ticking = false;
  const updateScroll = () => {
    ticking = false;
    if (!siteHeader) return;
    const y = window.scrollY;
    const dir = Math.sign(y - lastY);
    const menuOpen = menuToggle?.getAttribute("aria-expanded") === "true";
    const maxScroll = document.documentElement.scrollHeight - innerHeight;
    if (navShell) {
      const progress = maxScroll > 0 ? Math.min(1, Math.max(0, y / maxScroll)) : 0;
      navShell.style.setProperty("--progress", progress.toFixed(4));
    }

    if (y <= 40 || menuOpen) {
      siteHeader.classList.remove("is-compact", "is-hidden");
      distance = 0;
    } else if (dir) {
      if (dir !== lastDir) distance = 0;
      distance += Math.abs(y - lastY);
      if (distance > 10) {
        const down = dir > 0;
        siteHeader.classList.toggle("is-hidden", down);
        siteHeader.classList.toggle("is-compact", down);
        distance = 0;
      }
    }
    if (maxScroll > 200 && y >= maxScroll - 4) siteHeader.classList.remove("is-hidden");
    if (dir) lastDir = dir;
    lastY = y;
  };
  addEventListener("scroll", () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(updateScroll);
  }, { passive: true });
  updateScroll();

  // Mobile navigation.
  const setMenu = open => {
    if (!menuToggle || !navLinks) return;
    const isOpen = Boolean(open);
    menuToggle.setAttribute("aria-expanded", String(isOpen));
    navLinks.classList.toggle("is-open", isOpen);
    body.classList.toggle("menu-open", isOpen && mobileView.matches);
    if (menuLabel) menuLabel.textContent = isOpen ? "Close" : "Menu";
    if (isOpen && siteHeader) siteHeader.classList.remove("is-hidden", "is-compact");
    if (!isOpen) lastY = window.scrollY;
  };
  menuToggle?.addEventListener("click", () =>
    setMenu(menuToggle.getAttribute("aria-expanded") !== "true")
  );
  navLinks?.addEventListener("click", e => {
    if (e.target.closest("a")) setMenu(false);
  });

  addEventListener("resize", () => {
    syncIndicator();
    if (!mobileView.matches && menuToggle?.getAttribute("aria-expanded") === "true") setMenu(false);
  }, { passive: true });

  // Project category filters with a gliding pill, echoing the navbar indicator.
  const filterBar = document.querySelector(".v2 .filters");
  const filters = document.querySelectorAll("[data-filter]");
  let activeFilter = [...filters].find(b => b.getAttribute("aria-pressed") === "true") || null;
  const moveFilter = btn => {
    if (!filterBar) return;
    if (!btn) { filterBar.style.setProperty("--filter-o", "0"); return; }
    const parent = filterBar.getBoundingClientRect();
    const rect = btn.getBoundingClientRect();
    filterBar.style.setProperty("--filter-x", `${(rect.left - parent.left).toFixed(1)}px`);
    filterBar.style.setProperty("--filter-w", `${rect.width.toFixed(1)}px`);
    filterBar.style.setProperty("--filter-o", "1");
  };
  moveFilter(activeFilter);
  if (filterBar && "ResizeObserver" in window) {
    const filterRO = new ResizeObserver(() => moveFilter(activeFilter));
    filterRO.observe(filterBar);
    filters.forEach(b => filterRO.observe(b));
  }
  filters.forEach(btn => btn.addEventListener("click", () => {
    activeFilter = btn;
    moveFilter(btn);
    filters.forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
    document.querySelectorAll("[data-group]").forEach(card => {
      card.hidden = btn.dataset.filter !== "all" && card.dataset.group !== btn.dataset.filter;
    });
  }));

  // Contact form opens WhatsApp with the message prefilled.
  const form = document.querySelector("#wa-form");
  form?.addEventListener("submit", e => {
    e.preventDefault();
    const name = form.querySelector("#name").value.trim();
    const msg = form.querySelector("#msg").value.trim();
    if (!msg) return;
    window.open(form.action + "?text=" + encodeURIComponent((name ? "Hi Taha, I'm " + name + ".\n" : "") + msg), "_blank", "noopener");
  });

  // Prefetch internal pages on hover/touch so navigation feels instant.
  const seen = new Set();
  const prefetch = e => {
    const a = e.target.closest?.("a[href]");
    if (!a || a.origin !== location.origin || !a.pathname.endsWith(".html") ||
        seen.has(a.pathname) || navigator.connection?.saveData ||
        /^[23]g$/.test(navigator.connection?.effectiveType || "")) return;
    seen.add(a.pathname);
    const link = document.createElement("link");
    link.rel = "prefetch";
    link.href = a.href;
    document.head.append(link);
  };
  addEventListener("pointerover", prefetch, { passive: true });
  addEventListener("touchstart", prefetch, { passive: true });

  addEventListener("keydown", e => {
    if (e.key === "Escape" && menuToggle?.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      menuToggle.focus();
    }
  });
  addEventListener("click", e => {
    if (!e.target.closest(".nav-shell")) setMenu(false);
  });
})();
