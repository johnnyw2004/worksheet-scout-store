/* ============================================
   Worksheet Scout - Main JavaScript
   ============================================ */

// --- Mobile Navigation Toggle ---
document.addEventListener('DOMContentLoaded', function() {
  const navToggle = document.querySelector('.nav-toggle');
  const navLinks = document.querySelector('.nav-links');

  if (navToggle && navLinks) {
    navToggle.addEventListener('click', function() {
      navLinks.classList.toggle('open');
    });

    // Close nav when clicking a link (mobile)
    navLinks.querySelectorAll('a').forEach(function(link) {
      link.addEventListener('click', function() {
        navLinks.classList.remove('open');
      });
    });
  }

  // --- Back to Top Button ---
  const backToTop = document.querySelector('.back-to-top');
  if (backToTop) {
    window.addEventListener('scroll', function() {
      if (window.scrollY > 400) {
        backToTop.classList.add('show');
      } else {
        backToTop.classList.remove('show');
      }
    });

    backToTop.addEventListener('click', function() {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // --- Download links on Thank You page ---
  // If there's a download link that needs a timer or click tracking,
  // we handle it here. The actual download is a direct link to the file.
  const downloadLinks = document.querySelectorAll('.download-link');
  downloadLinks.forEach(function(link) {
    link.addEventListener('click', function(e) {
      console.log('Download started:', link.getAttribute('data-product'));
      // Could add analytics tracking here
    });
  });

  // --- Newsletter form (simple placeholder) ---
  const newsletterForm = document.querySelector('.newsletter-form');
  if (newsletterForm) {
    newsletterForm.addEventListener('submit', function(e) {
      e.preventDefault();
      const email = newsletterForm.querySelector('input[type="email"]').value;
      if (email) {
        // Placeholder: in production this would go to a mailing list service
        alert('Thanks for subscribing! We\'ll keep you posted on new worksheets.');
        newsletterForm.querySelector('input[type="email"]').value = '';
      }
    });
  }
});