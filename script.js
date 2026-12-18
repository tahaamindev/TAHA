(() => {
  const projects = window.portfolioProjects || [];
  const galleryItems = window.portfolioGallery || [];
  const projectGrid = document.querySelector("#project-grid");
  const galleryGrid = document.querySelector("#gallery-grid");
  const lightboxDialog = document.querySelector("#lightbox-dialog");
  const cursor = document.querySelector(".cursor-orb");
  const siteHeader = document.querySelector(".site-header");
  const menuToggle = document.querySelector(".menu-toggle");
  const navLinks = document.querySelector("#site-navigation");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  let galleryTrigger = null;
  let galleryIndex = 0;

  document.body.classList.add("js-ready");
  document.querySelector("#current-year").textContent = new Date().getFullYear();
  requestAnimationFrame(() => siteHeader.classList.add("is-visible"));

  let previousScrollY = window.scrollY;
  let lastScrollDirection = 0;
  let directionDistance = 0;
  let scrollFrame = 0;
  window.addEventListener("scroll", () => {
    if (scrollFrame) return;
    scrollFrame = requestAnimationFrame(() => {
      const currentScrollY = window.scrollY;
      const scrollDelta = currentScrollY - previousScrollY;
      const menuIsOpen = menuToggle.getAttribute("aria-expanded") === "true";
      const scrollDirection = Math.sign(scrollDelta);

      if (currentScrollY <= 32 || menuIsOpen) {
        siteHeader.classList.remove("is-compact");
        directionDistance = 0;
      } else if (scrollDirection) {
        if (scrollDirection !== lastScrollDirection) directionDistance = 0;
        directionDistance += Math.abs(scrollDelta);
        if (directionDistance > 8) {
          siteHeader.classList.toggle("is-compact", scrollDirection > 0);
          directionDistance = 0;
        }
      }

      if (scrollDirection) lastScrollDirection = scrollDirection;
      previousScrollY = currentScrollY;
      scrollFrame = 0;
    });
  }, { passive: true });

  function createProjectCard(project, index) {
    const card = document.createElement("article");
    card.className = `project-card${index === 0 ? " project-card-featured" : ""}`;

    const imageWrap = document.createElement("span");
    imageWrap.className = "project-image-wrap";
    const image = document.createElement("img");
    image.src = project.image;
    image.alt = project.imageAlt;
    image.width = 1365;
    image.height = 767;
    image.loading = "lazy";
    image.decoding = "async";
    imageWrap.append(image);

    if (project.preview) {
      const preview = document.createElement("a");
      preview.className = "project-preview-link";
      preview.href = project.preview;
      preview.target = "_blank";
      preview.rel = "noopener noreferrer";
      preview.setAttribute("aria-label", `Preview ${project.name} (opens in a new tab)`);
      preview.textContent = "PREVIEW";
      imageWrap.append(preview);
    }

    const detail = document.createElement("span");
    detail.className = "project-detail";
    const category = document.createElement("span");
    category.className = "project-category";
    category.textContent = project.category;
    const title = document.createElement("span");
    title.className = "project-title";
    title.textContent = project.name;
    detail.append(category, title);
    card.append(imageWrap, detail);
    return card;
  }

  projects.forEach((project, index) => projectGrid.append(createProjectCard(project, index)));

  function createGalleryCard(item, index) {
    const card = item.link ? document.createElement("a") : document.createElement("button");
    if (card instanceof HTMLButtonElement) {
      card.type = "button";
      card.dataset.galleryIndex = String(index);
      card.setAttribute("aria-label", `Open ${item.category.toLowerCase()}: ${item.caption}`);
    } else {
      card.href = item.link;
      card.target = "_blank";
      card.rel = "noopener noreferrer";
      card.setAttribute("aria-label", `Visit ${item.category.toLowerCase()} website (opens in a new tab)`);
    }
    card.className = "gallery-card";

    const image = document.createElement("img");
    image.src = item.image;
    image.alt = item.alt;
    image.width = 2000;
    image.height = 1125;
    image.loading = "lazy";
    image.decoding = "async";

    const detail = document.createElement("span");
    detail.className = "gallery-detail";
    const category = document.createElement("span");
    category.className = "gallery-category";
    category.textContent = item.category;
    const caption = document.createElement("span");
    caption.className = "gallery-caption";
    caption.textContent = item.caption;
    detail.append(category, caption);
    card.append(image, detail);
    return card;
  }

  galleryItems.forEach((item, index) => galleryGrid.append(createGalleryCard(item, index)));

  function closeDialog(dialog, trigger) {
    if (dialog.open) dialog.close();
    if (cursor && cursor.parentElement !== document.body) document.body.append(cursor);
    if (trigger?.isConnected) trigger.focus();
  }

  function showGalleryItem(index) {
    if (!galleryItems.length) return;
    galleryIndex = (index + galleryItems.length) % galleryItems.length;
    const item = galleryItems[galleryIndex];
    const image = lightboxDialog.querySelector(".lightbox-image");
    image.src = item.image;
    image.alt = item.alt;
    lightboxDialog.querySelector(".lightbox-caption").textContent = `${item.category}: ${item.caption}`;
    const hasMultipleItems = galleryItems.length > 1;
    lightboxDialog.querySelector(".lightbox-previous").hidden = !hasMultipleItems;
    lightboxDialog.querySelector(".lightbox-next").hidden = !hasMultipleItems;
  }

  galleryGrid.addEventListener("click", (event) => {
    const card = event.target.closest("[data-gallery-index]");
    if (!card) return;
    galleryTrigger = card;
    showGalleryItem(Number(card.dataset.galleryIndex));
    lightboxDialog.showModal();
    if (document.body.classList.contains("custom-cursor-ready")) lightboxDialog.append(cursor);
    lightboxDialog.querySelector(".lightbox-close").focus();
  });
  lightboxDialog.querySelector(".lightbox-close").addEventListener("click", () => {
    closeDialog(lightboxDialog, galleryTrigger);
  });
  lightboxDialog.addEventListener("click", (event) => {
    if (event.target === lightboxDialog) closeDialog(lightboxDialog, galleryTrigger);
  });
  lightboxDialog.addEventListener("cancel", (event) => {
    event.preventDefault();
    closeDialog(lightboxDialog, galleryTrigger);
  });
  lightboxDialog.querySelector(".lightbox-previous").addEventListener("click", () => showGalleryItem(galleryIndex - 1));
  lightboxDialog.querySelector(".lightbox-next").addEventListener("click", () => showGalleryItem(galleryIndex + 1));
  lightboxDialog.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft") showGalleryItem(galleryIndex - 1);
    if (event.key === "ArrowRight") showGalleryItem(galleryIndex + 1);
  });

  function setMenuOpen(isOpen) {
    menuToggle.setAttribute("aria-expanded", String(isOpen));
    navLinks.classList.toggle("is-open", isOpen);
    if (isOpen) siteHeader.classList.add("is-visible");
  }

  menuToggle.addEventListener("click", () => {
    setMenuOpen(menuToggle.getAttribute("aria-expanded") !== "true");
  });
  navLinks.addEventListener("click", (event) => {
    if (event.target.closest("a")) setMenuOpen(false);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    if (lightboxDialog.open) {
      event.preventDefault();
      closeDialog(lightboxDialog, galleryTrigger);
      return;
    }
    if (projectDialog.open) {
      event.preventDefault();
      closeDialog(projectDialog, projectTrigger);
      return;
    }
    if (menuToggle.getAttribute("aria-expanded") === "true") {
      setMenuOpen(false);
      menuToggle.focus();
    }
  });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".nav-shell")) setMenuOpen(false);
  });

  const revealTargets = document.querySelectorAll(".section-heading, .about-copy, .education-item, .card, .skill-row, .tool-card, .project-card, .gallery-card, .travel-copy, .contact-intro, .social-grid a, .hobby-card");
  if ("IntersectionObserver" in window && !reduceMotion.matches) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.12 });
    revealTargets.forEach((target) => {
      target.classList.add("reveal");
      revealObserver.observe(target);
    });
  }

  // --- PDF modal (result cards) ---
  const pdfModal = document.getElementById("pdfModal");
  const pdfEmbed = document.getElementById("pdfEmbed");
  const pdfTitle = document.getElementById("modalPdfTitle");
  const pdfFallback = document.getElementById("pdfFallback");
  const pdfFallbackLink = document.getElementById("fallbackLink");
  const pdfClose = document.getElementById("modalClose");

  function openPdfModal(pdf, title) {
    if (!pdfModal) return;
    pdfTitle.textContent = title;
    pdfEmbed.src = pdf;
    pdfFallbackLink.href = pdf;
    pdfFallback.style.display = "none";
    pdfEmbed.style.display = "block";
    pdfModal.showModal();
  }

  function closePdfModal() {
    if (!pdfModal) return;
    pdfModal.close();
    pdfEmbed.src = "";
    pdfFallback.style.display = "none";
    pdfEmbed.style.display = "block";
  }

  pdfClose?.addEventListener("click", closePdfModal);
  pdfModal?.addEventListener("click", (event) => {
    if (event.target === pdfModal) closePdfModal();
  });
  pdfModal?.addEventListener("contextmenu", (event) => event.preventDefault());
  pdfEmbed?.addEventListener("contextmenu", (event) => event.preventDefault());
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closePdfModal();
  });

  const cursorQuery = window.matchMedia("(hover: hover) and (pointer: fine)");
  if (cursorQuery.matches && !reduceMotion.matches) {
    document.body.classList.add("custom-cursor-ready");
    let frame = 0;
    let pointerX = 0;
    let pointerY = 0;
    window.addEventListener("pointermove", (event) => {
      pointerX = event.clientX;
      pointerY = event.clientY;
      if (frame) return;
      frame = requestAnimationFrame(() => {
        const edge = 8;
        const maxX = Math.max(edge, document.documentElement.clientWidth - edge);
        const maxY = Math.max(edge, window.innerHeight - edge);
        const x = Math.min(Math.max(pointerX, edge), maxX);
        const y = Math.min(Math.max(pointerY, edge), maxY);
        cursor.style.transform = `translate3d(${x}px, ${y}px, 0)`;
        cursor.classList.add("is-visible");
        frame = 0;
      });
    }, { passive: true });
    document.addEventListener("pointerover", (event) => {
      cursor.classList.toggle("is-hovering", Boolean(event.target.closest("a, button")));
    });
    document.addEventListener("pointerout", (event) => {
      if (event.target.closest("a, button")) cursor.classList.remove("is-hovering");
    });
  }
  })();


