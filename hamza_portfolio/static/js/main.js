/**
 * Hamza Khan Portfolio — main.js
 * Handles: AOS init, navbar scroll effect, typing animation,
 *          counter animation, skill-bar animation, contact form (AJAX + validation)
 */

/* ─────────────────────────────────────────────────────────
   1.  AOS (Animate On Scroll) init
───────────────────────────────────────────────────────── */
document.addEventListener("DOMContentLoaded", () => {
  if (typeof AOS !== "undefined") {
    AOS.init({
      once:     true,
      offset:   80,
      easing:   "ease-out-cubic",
      duration: 700,
    });
  }

  /* ─────────────────────────────────────────────────────────
     2.  Navbar: add "scrolled" class after 50 px
  ───────────────────────────────────────────────────────── */
  const navbar = document.getElementById("mainNavbar");
  if (navbar) {
    const onScroll = () =>
      navbar.classList.toggle("scrolled", window.scrollY > 50);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll(); // run once on load
  }

  /* ─────────────────────────────────────────────────────────
     3.  Typing / greeting animation (home page only)
  ───────────────────────────────────────────────────────── */
  const typingEl = document.getElementById("typingText");
  if (typingEl) {
    const phrases = [
      "Welcome!",
      "Hello! 👋",
      "Hi there!",
      "Marhaba! 🇵🇰",
    ];
    let phraseIdx = 0;
    let charIdx = 0;
    let isDeleting = false;
    let typingTimeout;

    function type() {
      const current = phrases[phraseIdx];
      if (isDeleting) {
        typingEl.textContent = current.substring(0, --charIdx);
      } else {
        typingEl.textContent = current.substring(0, ++charIdx);
      }

      let speed = isDeleting ? 60 : 100;

      if (!isDeleting && charIdx === current.length) {
        speed = 1600; // pause at end
        isDeleting = true;
      } else if (isDeleting && charIdx === 0) {
        isDeleting = false;
        phraseIdx = (phraseIdx + 1) % phrases.length;
        speed = 400;
      }

      typingTimeout = setTimeout(type, speed);
    }

    type();
  }

  /* ─────────────────────────────────────────────────────────
     4.  Counter animation (stat numbers in hero)
  ───────────────────────────────────────────────────────── */
  const counters = document.querySelectorAll(".hk-stat-number");
  if (counters.length > 0) {
    const animateCounter = (el) => {
      const target = parseInt(el.dataset.target, 10);
      const duration = 1500;
      const step = Math.ceil(duration / target);
      let current = 0;
      const timer = setInterval(() => {
        current += 1;
        el.textContent = current;
        if (current >= target) {
          el.textContent = target;
          clearInterval(timer);
        }
      }, step);
    };

    // Trigger counters when hero is visible
    const heroSection = document.getElementById("hero");
    if (heroSection) {
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (e.isIntersecting) {
              counters.forEach(animateCounter);
              observer.disconnect();
            }
          });
        },
        { threshold: 0.3 }
      );
      observer.observe(heroSection);
    }
  }

  /* ─────────────────────────────────────────────────────────
     5.  Skill progress-bar animation (about page)
  ───────────────────────────────────────────────────────── */
  const bars = document.querySelectorAll(".hk-progress-bar");
  if (bars.length > 0) {
    const animateBars = () => {
      bars.forEach((bar) => {
        const width = bar.dataset.width + "%";
        bar.style.width = width;
      });
    };

    // Trigger after a short delay so AOS fade-in completes first
    const skillSection = document.querySelector(".hk-progress-track");
    if (skillSection) {
      const obs = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            if (e.isIntersecting) {
              animateBars();
              obs.disconnect();
            }
          });
        },
        { threshold: 0.1 }
      );
      obs.observe(skillSection.closest("section") || skillSection);
    }
  }

  /* ─────────────────────────────────────────────────────────
     6.  Contact form — client-side validation + AJAX submit
  ───────────────────────────────────────────────────────── */
  const contactForm = document.getElementById("contactForm");
  if (contactForm) {
    const toast     = document.getElementById("formToast");
    const toastBody = document.getElementById("toastBody");
    const submitBtn = document.getElementById("submitBtn");
    const btnText   = document.getElementById("btnText");
    const btnLoader = document.getElementById("btnLoader");
    const charCounter = document.getElementById("charCounter");
    const msgField    = document.getElementById("contactMessage");

    // Live character counter
    if (msgField && charCounter) {
      msgField.addEventListener("input", () => {
        const len = msgField.value.length;
        charCounter.textContent =
          len < 10 ? `${len} / 10 minimum` : `${len} characters`;
        charCounter.style.color =
          len < 10 ? "var(--hk-gold)" : "var(--hk-teal)";
      });
    }

    // Show toast helper
    const showToast = (type, html) => {
      toast.className = `hk-toast ${type}`;
      toastBody.innerHTML =
        `<i class="fa-solid ${
          type === "success" ? "fa-circle-check" : "fa-circle-xmark"
        } me-2"></i>${html}`;
      toast.scrollIntoView({ behavior: "smooth", block: "nearest" });
      // Auto-hide success after 6 s
      if (type === "success") setTimeout(() => (toast.className = "hk-toast"), 6000);
    };

    // Set loading state
    const setLoading = (loading) => {
      submitBtn.disabled = loading;
      btnText.classList.toggle("d-none", loading);
      btnLoader.classList.toggle("d-none", !loading);
    };

    contactForm.addEventListener("submit", async (e) => {
      e.preventDefault();

      // ---- Bootstrap native validation ----
      if (!contactForm.checkValidity()) {
        contactForm.classList.add("was-validated");
        showToast("error", "Please fill in all required fields correctly.");
        return;
      }
      contactForm.classList.remove("was-validated");

      setLoading(true);
      toast.className = "hk-toast"; // hide previous toast

      try {
        const resp = await fetch("/contact", {
          method: "POST",
          body:   new FormData(contactForm),
        });

        const data = await resp.json();

        if (data.success) {
          showToast("success", data.message);
          contactForm.reset();
          if (charCounter) {
            charCounter.textContent = "0 / 10 minimum";
            charCounter.style.color = "";
          }
        } else {
          const msgs = (data.errors || ["An error occurred."]).join("<br>");
          showToast("error", msgs);
        }
      } catch (err) {
        showToast("error", "Network error — please try again later.");
      } finally {
        setLoading(false);
      }
    });
  }

  /* ─────────────────────────────────────────────────────────
     7.  Smooth scroll for anchor links (fallback)
  ───────────────────────────────────────────────────────── */
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", (e) => {
      const target = document.querySelector(anchor.getAttribute("href"));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
  });
});
