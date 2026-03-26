/* =============================================
   PDP JUNIOR — MAIN JS
   ============================================= */

document.addEventListener('DOMContentLoaded', function () {

  // ── Sticky header shadow ──
  const header = document.getElementById('header');
  if (header) {
    window.addEventListener('scroll', () => {
      header.classList.toggle('scrolled', window.scrollY > 20);
    });
  }

  // ── Burger menu ──
  const burger = document.getElementById('burger');
  const nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', () => {
      const isOpen = nav.style.display === 'flex';
      nav.style.cssText = isOpen
        ? ''
        : 'display:flex;flex-direction:column;position:fixed;top:72px;left:0;right:0;background:white;padding:20px 24px;gap:4px;box-shadow:0 8px 24px rgba(0,0,0,0.1);z-index:999;border-bottom:1px solid var(--border)';
      burger.classList.toggle('open', !isOpen);
    });

    // Close on link click
    nav.querySelectorAll('.nav__link').forEach(link => {
      link.addEventListener('click', () => {
        nav.style.cssText = '';
        burger.classList.remove('open');
      });
    });
  }

  // ── Auto-dismiss messages ──
  const messages = document.querySelectorAll('.message');
  messages.forEach(msg => {
    setTimeout(() => {
      msg.style.transition = 'all 0.4s ease';
      msg.style.transform = 'translateX(120%)';
      msg.style.opacity = '0';
      setTimeout(() => msg.remove(), 400);
    }, 4000);
  });

  // ── Counter animation ──
  function animateCounter(el, target, duration = 1500) {
    let start = 0;
    const step = target / (duration / 16);
    const timer = setInterval(() => {
      start += step;
      if (start >= target) {
        el.textContent = target;
        clearInterval(timer);
      } else {
        el.textContent = Math.floor(start);
      }
    }, 16);
  }

  // ── Intersection observer for animations ──
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15 });

  document.querySelectorAll('.course-card, .why-card, .mentor-card, .review-card, .portfolio-card, .team-card, .value-card, .leader-card').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(24px)';
    el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
    observer.observe(el);
  });

  // Add visible class style
  const style = document.createElement('style');
  style.textContent = '.visible { opacity: 1 !important; transform: translateY(0) !important; }';
  document.head.appendChild(style);

  // ── Stagger animation for grids ──
  document.querySelectorAll('.courses-grid, .why__grid, .mentors-grid, .reviews__grid, .portfolio-grid, .team-grid, .mentors-full-grid, .values-grid').forEach(grid => {
    const children = grid.children;
    Array.from(children).forEach((child, i) => {
      child.style.transitionDelay = `${i * 80}ms`;
    });
  });

  // ── Smooth reveal for page hero ──
  const pageHero = document.querySelector('.page-hero__inner');
  if (pageHero) {
    pageHero.style.opacity = '0';
    pageHero.style.transform = 'translateY(20px)';
    pageHero.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    requestAnimationFrame(() => {
      pageHero.style.opacity = '1';
      pageHero.style.transform = 'translateY(0)';
    });
  }

});
